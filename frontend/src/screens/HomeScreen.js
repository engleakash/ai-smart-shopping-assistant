import {View,Text,TextInput,Button,StyleSheet} from 'react-native';
export default function HomeScreen(){return <View style={s.c}><Text style={s.h}>AI Smart Shopping 🛒</Text><Text>Type cheyyandi: '1 litre paalu, 12 gudlu under 500'</Text><Text>Mock demo prices — real price platform lo confirm cheyyandi.</Text></View>;}
const s=StyleSheet.create({c:{flex:1,padding:20,gap:10},h:{fontSize:22,fontWeight:'bold'},i:{borderWidth:1,padding:10,borderRadius:8}});
