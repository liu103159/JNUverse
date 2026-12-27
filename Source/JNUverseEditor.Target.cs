using UnrealBuildTool;
public class JNUverseEditorTarget : TargetRules {
 public JNUverseEditorTarget(TargetInfo target): base(target){
 Type=TargetType.Editor;
 DefaultBuildSettings=BuildSettingsVersion.Latest;
 ExtraModuleNames.Add("JNUverse");
 }
}
