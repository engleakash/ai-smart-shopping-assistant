import {View,Text,TextInput,Button,StyleSheet} from 'react-native';
import {useEffect,useState} from 'react';import {getHistory} from '../services/api';export default function HistoryScreen(){const [h,setH]=useState([]);useEffect(()=>{getHistory().then(setH)},[]);return <View style={s.c}><Text style={s.h}>History</Text>{h.map(x=><Text key={x.id}>{x.text}</Text>)}</View>;}
const s=StyleSheet.create({c:{flex:1,padding:20,gap:10},h:{fontSize:22,fontWeight:'bold'},i:{borderWidth:1,padding:10,borderRadius:8}});
