import { useState } from 'react';
import { View, Text, Button, ScrollView } from 'react-native';
import HomeScreen from './src/screens/HomeScreen';
import ChatScreen from './src/screens/ChatScreen';
import SearchScreen from './src/screens/SearchScreen';
import ComparisonScreen from './src/screens/ComparisonScreen';
import CartScreen from './src/screens/CartScreen';
import HistoryScreen from './src/screens/HistoryScreen';
import PreferencesScreen from './src/screens/PreferencesScreen';
import SettingsScreen from './src/screens/SettingsScreen';

const PAGES = { Home: HomeScreen, Chat: ChatScreen, Search: SearchScreen,
  Comparison: ComparisonScreen, Cart: CartScreen, History: HistoryScreen,
  Preferences: PreferencesScreen, Settings: SettingsScreen };

export default function App() {
  const [page, setPage] = useState('Home');
  const Page = PAGES[page];
  return (
    <View style={{ flex: 1, paddingTop: 40 }}>
      <ScrollView horizontal>
        {Object.keys(PAGES).map(p => <Button key={p} title={p} onPress={() => setPage(p)} />)}
      </ScrollView>
      <Page />
    </View>
  );
}
