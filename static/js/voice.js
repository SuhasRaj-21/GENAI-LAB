const mic=document.getElementById("micButton");
if(mic){
  const SpeechRecognition=window.SpeechRecognition||window.webkitSpeechRecognition;
  const languageLocales={en:"en-IN",kn:"kn-IN",hi:"hi-IN",ta:"ta-IN",te:"te-IN",ml:"ml-IN",bn:"bn-IN",mr:"mr-IN",gu:"gu-IN",pa:"pa-IN",or:"or-IN",as:"as-IN"};
  const recognition=SpeechRecognition?new SpeechRecognition():null;
  let recorder=null,stream=null,chunks=[],mode="idle",stopTimer=null,meterTimer=null,audioContext=null,soundDetected=false;

  function setMicState(state,label){
    mode=state;
    mic.classList.toggle("listening",state==="recognizing"||state==="recording");
    mic.disabled=state==="permission"||state==="transcribing";
    mic.title=label;
    mic.setAttribute("aria-label",label);
  }

  function stopTracks(){
    if(stream)stream.getTracks().forEach(track=>track.stop());
    stream=null;
  }

  async function stopAudioMeter(){
    clearInterval(meterTimer);
    meterTimer=null;
    if(audioContext){
      const context=audioContext;
      audioContext=null;
      await context.close().catch(()=>{});
    }
  }

  async function startAudioMeter(){
    const AudioContextType=window.AudioContext||window.webkitAudioContext;
    if(!AudioContextType){soundDetected=true;return}
    try{
      audioContext=new AudioContextType();
      const analyser=audioContext.createAnalyser();
      const source=audioContext.createMediaStreamSource(stream);
      const samples=new Float32Array(analyser.fftSize);
      source.connect(analyser);
      await audioContext.resume();
      meterTimer=setInterval(()=>{
        analyser.getFloatTimeDomainData(samples);
        let energy=0;
        for(const sample of samples)energy+=sample*sample;
        const rms=Math.sqrt(energy/samples.length);
        if(rms>0.012)soundDetected=true;
      },100);
    }catch(error){
      await stopAudioMeter();
      soundDetected=true;
    }
  }

  async function transcribe(blob){
    if(!blob.size){setMicState("idle","Voice input");toast("No audio was captured. Please try again.");return}
    setMicState("transcribing","Transcribing recording");
    toast("Transcribing with Gemini...");
    try{
      const body=new FormData();
      const language=document.getElementById("chatLanguage")?.value||"auto";
      body.append("audio",blob,`voice.${blob.type.includes("ogg")?"ogg":blob.type.includes("mp4")?"mp4":"webm"}`);
      body.append("language",language);
      const response=await fetch("/api/transcribe",{method:"POST",body});
      const result=await response.json();
      if(!response.ok)throw new Error(result.error||"Could not transcribe the recording.");
      const input=document.getElementById("chatInput");
      input.value=result.transcript||"";
      input.dispatchEvent(new Event("input",{bubbles:true}));
      input.focus();
      if(result.transcript)toast("Transcription ready — review it, then send.");
      else toast("No speech was detected. Please try again.");
    }catch(error){
      toast(error.message||"Transcription failed. Please try again.");
    }finally{
      setMicState("idle","Voice input");
    }
  }

  async function startRecorderFallback(){
    if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder){
      setMicState("idle","Voice input");
      toast("Voice input needs microphone access and MediaRecorder support. You can type instead.");
      return;
    }
    setMicState("permission","Requesting microphone permission");
    try{
      stream=await navigator.mediaDevices.getUserMedia({audio:true});
      soundDetected=false;
      await startAudioMeter();
      const mimeType=["audio/webm;codecs=opus","audio/webm","audio/ogg;codecs=opus"].find(type=>MediaRecorder.isTypeSupported(type));
      recorder=mimeType?new MediaRecorder(stream,{mimeType}):new MediaRecorder(stream);
      chunks=[];
      recorder.ondataavailable=event=>{if(event.data.size)chunks.push(event.data)};
      recorder.onerror=()=>{stopTracks();stopAudioMeter();setMicState("idle","Voice input");toast("Audio recording failed. Check your microphone and try again.")};
      recorder.onstop=()=>{
        clearTimeout(stopTimer);
        const recording=new Blob(chunks,{type:recorder.mimeType||"audio/webm"});
        const hasSound=soundDetected;
        stopTracks();
        stopAudioMeter();
        recorder=null;
        if(!hasSound){setMicState("idle","Voice input");toast("No sound was detected. Check your microphone and try again.");return}
        transcribe(recording);
      };
      recorder.start();
      setMicState("recording","Stop voice recording");
      toast("Recording. Click the microphone again when you are done.");
      stopTimer=setTimeout(()=>{if(recorder?.state==="recording"){recorder.stop();toast("Recording stopped at 30 seconds.")}},30000);
    }catch(error){
      stopTracks();
      setMicState("idle","Voice input");
      toast(error.name==="NotAllowedError"?"Microphone access was denied. Allow microphone access in browser settings.":"Could not access the microphone. Check that it is connected and enabled.");
    }
  }

  if(recognition){
    recognition.continuous=false;
    recognition.interimResults=false;
    recognition.onresult=event=>{
      const transcript=event.results?.[0]?.[0]?.transcript?.trim();
      if(transcript){
        const input=document.getElementById("chatInput");
        input.value=transcript;
        input.dispatchEvent(new Event("input",{bubbles:true}));
        input.focus();
      }
    };
    recognition.onerror=event=>{
      if(event.error==="network"||event.error==="service-not-allowed"){
        setMicState("fallback","Switching to Gemini voice transcription");
        toast("Browser speech service is unavailable. Switching to Gemini voice transcription...");
        startRecorderFallback();
      }else{
        setMicState("idle","Voice input");
        const messages={
          "not-allowed":"Microphone access was denied. Allow microphone access in browser settings.",
          "audio-capture":"No microphone was found. Connect or enable a microphone.",
          "no-speech":"No speech was detected. Please try again.",
          "aborted":"Voice input was cancelled.",
        };
        toast(messages[event.error]||`Voice recognition failed (${event.error}). You can try again or type instead.`);
      }
    };
    recognition.onend=()=>{if(mode==="recognizing")setMicState("idle","Voice input")};
  }

  mic.addEventListener("click",()=>{
    if(mode==="recording"&&recorder?.state==="recording"){
      recorder.stop();
      return;
    }
    if(mode==="permission"||mode==="transcribing")return;
    if(!recognition){startRecorderFallback();return}
    try{
      const code=document.getElementById("chatLanguage")?.value||"auto";
      recognition.lang=languageLocales[code]||"en-IN";
      recognition.start();
      setMicState("recognizing","Listening for speech");
      toast("Listening...");
    }catch(error){
      setMicState("idle","Voice input");
      toast(error.name==="NotAllowedError"?"Microphone access was denied. Allow microphone access in browser settings.":"Could not start voice recognition. Try again or type instead.");
    }
  });
}
