using UnrealBuildTool;
public class JNUverseTarget : TargetRules {
 public JNUverseTarget(TargetInfo target): base(target){
 Type=TargetType.Game;
 DefaultBuildSettings=BuildSettingsVersion.Latest;
 ExtraModuleNames.Add("JNUverse");
 }
}
