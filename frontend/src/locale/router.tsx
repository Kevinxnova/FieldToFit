import { createContext, useContext } from 'react';
import { useNavigationType as useRouterNavigationType } from 'react-router';
import { saveReadingPosition } from '../components/workspace/readingPosition';
import { isReadingDestination, isReadingReturn } from '../components/workspace/readingSections';
import { Link as BaseLink, NavLink as BaseNavLink, Navigate as BaseNavigate, Routes as BaseRoutes, useLocation as baseLocation, useNavigate as baseNavigate, useSearchParams as baseSearchParams, createSearchParams, type URLSearchParamsInit, type NavigateOptions, type LinkProps, type NavLinkProps, type NavigateProps, type RoutesProps, type To, type NavigateFunction } from 'react-router';
import { canonicalPath, languagePath, useLanguage } from './language';
import { DisplayText } from './jsx-runtime';
export * from 'react-router';
function toLocale(to:To) { return typeof to==='string' ? languagePath(to) : {...to, ...(to.pathname ? {pathname:languagePath(to.pathname)} : {})}; }
export function Link(props:LinkProps) {
  useLanguage();const source=baseLocation();
  const destination=typeof props.to==='string'?props.to:props.to.pathname||'';
  const detail=isReadingDestination(destination);
  // Routes matches the canonical path, but session storage is keyed by browser URL.
  const readingKey=languagePath(source.pathname)+source.search;
  const returning=/^\/(?:en\/)?for-you(?:#(?:technical-evolution-maps|llm-evolution))?$/.test(destination)||!!props.state?.readingRestore||!!props.state?.restoreReading;
  const remembered=source.state?.readingReturn;
  const to=returning&&isReadingReturn(remembered?.url)?remembered.url:props.to;
  let state=props.state;
  if(returning&&remembered){
    state={...props.state,restoreReading:true};
  }else if(detail&&isReadingReturn(readingKey)){
    state={...props.state,readingReturn:{url:readingKey+source.hash,id:props.state?.readingReturn?.id},restoreReading:false};
  }else if(detail&&remembered){
    // Following a previous study keeps the original filtered list as the return target.
    state={readingReturn:remembered,...props.state};
  }
  return <BaseLink {...props} state={state} to={toLocale(to)} onClick={event=>{props.onClick?.(event);if(!event.defaultPrevented)saveReadingPosition(readingKey,true);}}><DisplayText>{props.children}</DisplayText></BaseLink>;
}
export function NavLink(props:NavLinkProps) { useLanguage();return <BaseNavLink {...props} to={toLocale(props.to)}>{typeof props.children==='function' ? props.children : <DisplayText>{props.children}</DisplayText>}</BaseNavLink>; }
export function Navigate(props:NavigateProps) { useLanguage();return <BaseNavigate {...props} to={toLocale(props.to)}/>; }
export function useLocation() { const location=baseLocation();return {...location,pathname:canonicalPath(location.pathname)}; }
// An explicit location makes React Router report POP inside Routes, even for
// a new anchor link. Preserve the action so Back can restore saved positions.
const NavigationAction=createContext<ReturnType<typeof useRouterNavigationType>|null>(null);
export function Routes(props:RoutesProps) {
  const location=useLocation(), action=useRouterNavigationType();
  return <NavigationAction.Provider value={action}><BaseRoutes {...props} location={location}/></NavigationAction.Provider>;
}
export function useNavigationType() {
  const action=useContext(NavigationAction), fallback=useRouterNavigationType();
  return action??fallback;
}
export function useNavigate():NavigateFunction { const navigate=baseNavigate();useLanguage();return ((to:To|number,options?:any) => typeof to==='number' ? navigate(to) : navigate(toLocale(to),options)) as NavigateFunction; }
export function useSearchParams(defaultInit?:URLSearchParamsInit):[URLSearchParams,(next:URLSearchParamsInit|((previous:URLSearchParams)=>URLSearchParamsInit),options?:NavigateOptions)=>void] {
  const [params]=baseSearchParams(defaultInit);const navigate=useNavigate();const location=useLocation();
  return [params,(next,options)=>navigate(location.pathname+'?'+createSearchParams(typeof next==='function'?next(params):next).toString()+location.hash,options)];
}
