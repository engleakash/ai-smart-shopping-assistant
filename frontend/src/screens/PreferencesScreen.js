import {View,Text,TextInput,Button,StyleSheet} from 'react-native';
export default function PreferencesScreen(){return <View style={s.c}><Text style={s.h}>Preferences</Text><Text>Language: Telugu / English • Budget • Brand preference backend /preferences lo save avuthayi.</Text></View>;}
const s=StyleSheet.create({c:{flex:1,padding:20,gap:10},h:{fontSize:22,fontWeight:'bold'},i:{borderWidth:1,padding:10,borderRadius:8}});
