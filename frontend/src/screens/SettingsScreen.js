import {View,Text,TextInput,Button,StyleSheet} from 'react-native';
export default function SettingsScreen(){return <View style={s.c}><Text style={s.h}>Settings</Text><Text>API keys .env lone. Payment details store cheyyamu.</Text></View>;}
const s=StyleSheet.create({c:{flex:1,padding:20,gap:10},h:{fontSize:22,fontWeight:'bold'},i:{borderWidth:1,padding:10,borderRadius:8}});
