import { Captions, Clip, Composition, Track } from "@uberscene/kit";

export default function Video() {
  return (
    <Composition fps={30} width={1080} height={1920}>
      <Track id="main">
        <Clip id="hook" src="asset:talk" in={2} out={7} fit="cover" />
        <Clip id="point" src="asset:talk" in={10} out={16} fit="cover" />
      </Track>
      <Captions
        id="captions"
        src="asset:talk"
        style={{ size: 56 }}
        maxChars={28}
      />
    </Composition>
  );
}
