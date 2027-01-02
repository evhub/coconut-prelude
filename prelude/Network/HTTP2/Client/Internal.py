#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7fc2fc62

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP2/Client/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.Client.Internal: clients that deal with a connection's streams
themselves.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Exception import bracket  #11 (line in Coconut source)
from prelude.Control.Exception import try_  #11 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #12 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #12 (line in Coconut source)
from prelude.Control.Monad.STM import check  #12 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #12 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #12 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #12 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #12 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #12 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #25 (line in Coconut source)
from prelude.Network.Control.Flow import WindowSize  #26 (line in Coconut source)
from prelude.Network.Control.Flow import defaultMaxData  #26 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import Authority  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import Aux  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import Client  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import Request  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import RequestGivenUp  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import Response  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import Scheme  #27 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderList  #36 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutObj  #37 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamCancelled  #37 (line in Coconut source)
from prelude.Network.HTTP2.Frame import Cancel  #38 (line in Coconut source)
from prelude.Network.HTTP2.Frame import NoError  #38 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamId  #38 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import asHTTP2Error  #39 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import failure  #39 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import farewell  #39 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import finish  #39 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import isNormal  #39 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import runConnection  #39 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Context  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Stream  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Table  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import closeStream  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import control  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import endStreams  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import newContext  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import openStream  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import orGiveUp  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import sendPing  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import spawn  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import stopReading  #42 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import tokenHeaders  #56 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import Content  #57 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import Pieces  #57 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import failed  #57 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import prepared  #57 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import sendHeader  #57 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import sendPieces  #57 (line in Coconut source)
from prelude.Network.HTTP2.H2.Receiver import closeUnprocessed  #60 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Config  #61 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #61 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import RequestIsUnprocessed  #61 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Settings  #61 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import defaultSettings  #61 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import appsChanged  #64 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import newWatchdog  #64 (line in Coconut source)


class ClientConfig(_coconut.NamedTuple("ClientConfig", [("scheme", 'Scheme'), ("authority", 'Authority'), ("cacheLimit", 'int'), ("connectionWindowSize", 'WindowSize'), ("settings", 'Settings')])):  #67 (line in Coconut source)
    """
    data ClientConfig = ClientConfig {
        scheme :: Scheme,       -- b"https" with TLS
        authority :: Authority, -- the server's name, and maybe its port
        cacheLimit :: Int,      -- how many pushed responses to keep
        connectionWindowSize :: WindowSize,
        settings :: Settings
    }
    """  #82 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('scheme', 'authority', 'cacheLimit', 'connectionWindowSize', 'settings')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        scheme: Scheme  #67 (line in Coconut source)
        authority: Authority  #67 (line in Coconut source)
        cacheLimit: int  #67 (line in Coconut source)
        connectionWindowSize: WindowSize  #67 (line in Coconut source)
        settings: Settings  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scheme, authority, cacheLimit, connectionWindowSize, settings,) = _coconut.data_field_getters(5)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls,  #67 (line in Coconut source)
        scheme: Scheme=b"http",  #68 (line in Coconut source)
        authority: Authority="localhost",  #69 (line in Coconut source)
        cacheLimit: int=64,  #70 (line in Coconut source)
        connectionWindowSize: WindowSize=defaultMaxData,  #71 (line in Coconut source)
        settings: Settings=defaultSettings):  #72 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (scheme, authority, cacheLimit, connectionWindowSize, settings))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #67 (line in Coconut source)
        _field_defaults = {"scheme": __new__.__defaults__[0], "authority": __new__.__defaults__[1], "cacheLimit": __new__.__defaults__[2], "connectionWindowSize": __new__.__defaults__[3], "settings": __new__.__defaults__[4]}  #67 (line in Coconut source)
    __record_syntax__ = True  #83 (line in Coconut source)


    #: defaultClientConfig :: ClientConfig
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scheme', 'authority', 'cacheLimit', 'connectionWindowSize', 'settings'))  #83 (line in Coconut source)

defaultClientConfig: ClientConfig = ClientConfig()  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


# Requests:


def _isIPv6(authority: str) -> bool:  #93 (line in Coconut source)
    return ":" in authority and authority.count(":") > 1 and (  #93 (line in Coconut source)
        not authority.startswith("["))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isIPv6)  #93 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _authority_bytes(authority: str) -> bytes:  #98 (line in Coconut source)
    return _coconut_tail_call_of((f"[{authority}]" if _isIPv6(authority) else authority  #99 (line in Coconut source)
        ).encode)()  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_authority_bytes)  #98 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _header(cconfig: ClientConfig, out: OutObj) -> TokenHeaderList:  #103 (line in Coconut source)
    return _coconut_tail_call_of(tokenHeaders)([*(  #103 (line in Coconut source)
            [(mk(b":authority"), _authority_bytes(cconfig.authority)),]  #105 (line in Coconut source)
            if cconfig.authority  #106 (line in Coconut source)
            else []),  #107 (line in Coconut source)
        *([(mk(b":scheme"), cconfig.scheme),] if cconfig.scheme else []),  #109 (line in Coconut source)
        *out.outObjHeaders])  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #103 (line in Coconut source)


def _mine(table: Table) -> int:  #114 (line in Coconut source)
    return len([sid for sid in table.streams if sid % 2 == 1])  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mine)  #114 (line in Coconut source)


@do  #117 (line in Coconut source)
@_coconut_lazy_annotated  #118 (line in Coconut source)
async def _claimed(ctx: Context) -> STM[StreamId]:  #118 (line in Coconut source)
    """The number of a new stream, once the server takes another one."""  #119 (line in Coconut source)
    table = await readTVar(ctx.table)  #120 (line in Coconut source)
    if (isinstance)(table.end, Just):  #121 (line in Coconut source)
        return throwSTM(asHTTP2Error(table.end.x))  #122 (line in Coconut source)
    if (isinstance)(table.theirGoAway, Just) or table.next >= 2**31:  #123 (line in Coconut source)
        return throwSTM(RequestIsUnprocessed(nothing))  #124 (line in Coconut source)
    limit = table.peer.maxConcurrentStreams  #125 (line in Coconut source)
    await check((isinstance)(limit, Nothing) or _mine(table) < limit.x)  #126 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(next=table.next + 2))  #127 (line in Coconut source)
    return STM.__pure__(table.next)  #128 (line in Coconut source)



@do  #131 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
async def _opened(  #132 (line in Coconut source)
    ctx: Context,  #133 (line in Coconut source)
    method: bytes,  #134 (line in Coconut source)
    fields: TokenHeaderList,  #135 (line in Coconut source)
    content: Content,  #136 (line in Coconut source)
    giveUp: STM[T.Any]  #137 (line in Coconut source)
    ) -> STM[Stream]:  #138 (line in Coconut source)
    """A new stream, with a request on it."""  #139 (line in Coconut source)
    sid = await ((orElse)(_claimed(ctx), giveUp.__bind__(lambda _: throwSTM(RequestGivenUp()))))  #140 (line in Coconut source)
    stream = await openStream(ctx, sid, True, True, method)  #141 (line in Coconut source)
    await writeTVar(stream.giveUp, giveUp)  #142 (line in Coconut source)
    await sendHeader(ctx, stream, fields, content, True)  #143 (line in Coconut source)
    return STM.__pure__(stream)  #144 (line in Coconut source)



@do  #147 (line in Coconut source)
@_coconut_lazy_annotated  #148 (line in Coconut source)
async def _pushed(ctx: Context, key: (_coconut.typing.Tuple[bytes, bytes]), giveUp: STM[T.Any]) -> STM[Stream]:  #148 (line in Coconut source)
    """The stream of a response that the server has pushed already."""  #149 (line in Coconut source)
    table = await readTVar(ctx.table)  #150 (line in Coconut source)
    await check(key in table.pushed)  #151 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(  #152 (line in Coconut source)
        pushed=frozendict({k: s for k, s in table.pushed.items() if k != key})))  #153 (line in Coconut source)
    await writeTVar(table.pushed[key].giveUp, giveUp)  #155 (line in Coconut source)
    return STM.__pure__(table.pushed[key])  #156 (line in Coconut source)



def _method_and_path(out: OutObj) -> (_coconut.typing.Tuple[bytes, bytes]):  #159 (line in Coconut source)
    _coconut_where_fields_0 = {name.foldedCase: value for name, value in out.outObjHeaders}  #161 (line in Coconut source)


    return (_coconut_where_fields_0[b":method"], _coconut_where_fields_0[b":path"])  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method_and_path)  #159 (line in Coconut source)


@do  #164 (line in Coconut source)
@_coconut_lazy_annotated  #165 (line in Coconut source)
async def _asked(ctx: Context, cconfig: ClientConfig, req: Request) -> IO[Stream]:  #165 (line in Coconut source)
    """The stream of a request, which goes on being sent in another thread."""  #166 (line in Coconut source)
    out = req.outObj  #167 (line in Coconut source)
    key = _method_and_path(out)  #168 (line in Coconut source)
    ready = await atomically(  #169 (line in Coconut source)
        (orElse)(  #171 (line in Coconut source)
        _pushed(ctx, key, out.outObjGiveUp).__fmap__(Just),  #170 (line in Coconut source)
        STM.__pure__(nothing)))  #171 (line in Coconut source)
    if (isinstance)(ready, Just):  #173 (line in Coconut source)
        return IO.__pure__(ready.x)  #174 (line in Coconut source)
    content = await prepared(ctx.config, out.outObjBody, out.outObjTrailers)  #175 (line in Coconut source)
    stream = await atomically(  #176 (line in Coconut source)
        _opened(ctx, key[0], _header(cconfig, out), content, out.outObjGiveUp))  #177 (line in Coconut source)
    if (isinstance)(content, Pieces):  #179 (line in Coconut source)
        await IO(lambda: spawn(ctx, _sending(ctx, stream, content)))  #180 (line in Coconut source)
    return IO.__pure__(stream)  #181 (line in Coconut source)



@do  #184 (line in Coconut source)
@_coconut_lazy_annotated  #185 (line in Coconut source)
async def _sending(ctx: Context, stream: Stream, content: Content) -> IO[T.Any]:  #185 (line in Coconut source)
    result = await try_(sendPieces(ctx, stream, content), BaseException)  #186 (line in Coconut source)
    return (  #187 (line in Coconut source)
        IO(lambda: failed(ctx, stream, result.x))  #188 (line in Coconut source)
        if (isinstance)(result, Left)  #189 (line in Coconut source)
        else IO.__pure__(()))  #190 (line in Coconut source)



@do  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
async def _message(stream: Stream) -> STM[Response]:  #195 (line in Coconut source)
    incoming = await readTVar(stream.incoming)  #196 (line in Coconut source)
    _coconut_case_match_to_0 = incoming.message  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #198 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #198 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #198 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #198 (line in Coconut source)
            message = _coconut.unmatched  #198 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #198 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #198 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #198 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_2[0]  #198 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #198 (line in Coconut source)
        if _coconut_case_match_check_0:  #198 (line in Coconut source)
            message = _coconut_match_set_name_message  #198 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
        return STM.__pure__(Response(message))  #199 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #200 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #200 (line in Coconut source)
                err = _coconut.unmatched  #200 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #200 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #200 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #200 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3[0]  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #200 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #200 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_5[0]  #200 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_case_match_check_0:  #200 (line in Coconut source)
                err = _coconut_match_set_name_err  #200 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #200 (line in Coconut source)
            return throwSTM(err)  #201 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #202 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #202 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #202 (line in Coconut source)
                _coconut_case_match_check_0 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #202 (line in Coconut source)
            return STM.__empty__()  #203 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #197 (line in Coconut source)
                _coconut.match_already_handled()  #197 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #197 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #197 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #197 (line in Coconut source)
                    _coconut.match_already_handled()  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #197 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #197 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #197 (line in Coconut source)
            assert not _coconut.isinstance(incoming.message, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #197 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def getResponse(stream: Stream) -> IO[Response]:  #206 (line in Coconut source)
    """Waits for a stream's response."""  #207 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(orGiveUp(stream, _message(stream)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponse)  #206 (line in Coconut source)


@do  #211 (line in Coconut source)
@_coconut_lazy_annotated  #212 (line in Coconut source)
async def _dealt_with(ctx: Context, stream: Stream) -> STM[T.Any]:  #212 (line in Coconut source)
    """What happens once nobody wants any more of a response."""  #213 (line in Coconut source)
    incoming = await readTVar(stream.incoming)  #214 (line in Coconut source)
    if incoming.isOpen:  #215 (line in Coconut source)
        await closeStream(ctx, stream, StreamCancelled(), Just(Cancel))  #216 (line in Coconut source)
    return stopReading(ctx, stream)  #217 (line in Coconut source)



@_coconut_tco  #220 (line in Coconut source)
def _request(  #220 (line in Coconut source)
    ctx: Context,  #221 (line in Coconut source)
    cconfig: ClientConfig,  #222 (line in Coconut source)
    req: Request,  #223 (line in Coconut source)
    handler: _coconut.typing.Callable[[Response], IO[T.Any]]  #224 (line in Coconut source)
    ) -> IO[T.Any]:  #225 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def change(by: int) -> IO[T.Any]:  #226 (line in Coconut source)
        return _coconut_tail_call_of(IO(lambda: appsChanged(ctx.watchdog, by)).__bind__)(  #227 (line in Coconut source)
                lambda _: atomically(  #228 (line in Coconut source)
                    modifyTVar(ctx.table, lambda t: t._replace(running=t.running + by))))  #229 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #226 (line in Coconut source)


    return _coconut_tail_call_of(bracket)(  #234 (line in Coconut source)
        change(1),  #235 (line in Coconut source)
        lambda _: change(-1),  #236 (line in Coconut source)
        lambda _: bracket(  #237 (line in Coconut source)
            _asked(ctx, cconfig, req),  #238 (line in Coconut source)
            lambda stream: atomically(_dealt_with(ctx, stream)),  #239 (line in Coconut source)
            lambda stream: getResponse(stream).__bind__(handler)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #220 (line in Coconut source)


def _possible(table: Table) -> int:  #245 (line in Coconut source)
    _coconut_where_limit_0 = table.peer.maxConcurrentStreams  #248 (line in Coconut source)


    return (_coconut_where_limit_0.x if (isinstance)(_coconut_where_limit_0, Just) else 2**63 - 1  #246 (line in Coconut source)
        ) - _mine(table)  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_possible)  #245 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _aux(ctx: Context) -> Aux:  #251 (line in Coconut source)
    return _coconut_tail_call_of(Aux)(  #251 (line in Coconut source)
        readTVarIO(ctx.table).__fmap__(_possible),  #252 (line in Coconut source)
        atomically(sendPing(ctx, b"Haskell!")),  #253 (line in Coconut source)
        readTVar(ctx.table).__bind__(lambda table: check(  #254 (line in Coconut source)
            (isinstance)(table.theirGoAway, Just) or (isinstance)(table.end, Just))),  #255 (line in Coconut source)
        readTVar(ctx.table).__bind__(lambda table: check(table.running == 0)))  #257 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aux)  #251 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    Outcome = _coconut.TypeAliasType("Outcome", 'TVar[Maybe[Either[BaseException, T.Any]]]')  # type: _coconut.typing.TypeAlias  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    Outcome = _coconut_type_alias('Outcome', 'TVar[Maybe[Either[BaseException, T.Any]]]', _coconut.globals())  #264 (line in Coconut source)



@_coconut_tco  #267 (line in Coconut source)
def _new_context(cconfig: ClientConfig, config: Config, giveUp: STM[T.Any]) -> Context:  #267 (line in Coconut source)
    return _coconut_tail_call_of(newContext)(  #268 (line in Coconut source)
        False,  #269 (line in Coconut source)
        config,  #270 (line in Coconut source)
        cconfig.settings,  #271 (line in Coconut source)
        cconfig.connectionWindowSize,  #272 (line in Coconut source)
        newWatchdog(config.confTimeout, False),  #273 (line in Coconut source)
        lambda _ctx, _stream, _message: None,  #274 (line in Coconut source)
        scheme=cconfig.scheme,  #275 (line in Coconut source)
        authority=_authority_bytes(cconfig.authority),  #276 (line in Coconut source)
        cacheLimit=cconfig.cacheLimit,  #277 (line in Coconut source)
        giveUp=giveUp)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_context)  #267 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _running(ctx: Context, action: IO[T.Any]) -> T.Any:  #282 (line in Coconut source)
    """Runs a client's action, for as long as the connection lasts."""  #283 (line in Coconut source)
    outcome: Outcome = unIO(newTVarIO(_NOT_YET))  #284 (line in Coconut source)
    spawn(ctx, try_(action, BaseException).__bind__(lambda result: atomically(  #285 (line in Coconut source)
        writeTVar(outcome, Just(result)).__bind__(lambda _: finish(ctx)))))  #286 (line in Coconut source)
    return _coconut_tail_call_of(runConnection)(ctx, _coconut_partial(_conclude, ctx, outcome))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #282 (line in Coconut source)


_NOT_YET: Maybe[Either[BaseException, T.Any]] = Nothing()  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _conclude(ctx: Context, outcome: Outcome, err: _coconut.typing.Optional[BaseException]) -> T.Any:  #294 (line in Coconut source)
    _coconut_case_match_to_1 = unIO(readTVarIO(outcome))  #295 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #296 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #296 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #296 (line in Coconut source)
        result = _coconut.unmatched  #296 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #296 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #296 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #296 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_7[0]  #296 (line in Coconut source)
            _coconut_case_match_check_1 = True  #296 (line in Coconut source)
    if _coconut_case_match_check_1:  #296 (line in Coconut source)
        result = _coconut_match_set_name_result  #296 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #296 (line in Coconut source)
        farewell(ctx, NoError, b"no error")  #297 (line in Coconut source)
        return _coconut_tail_call_of(_result)(result)  #298 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #299 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #299 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #299 (line in Coconut source)
                _coconut_case_match_check_1 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #299 (line in Coconut source)
            pass  #300 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #295 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #295 (line in Coconut source)
                _coconut.match_already_handled()  #295 (line in Coconut source)
            else:  #295 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #295 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #295 (line in Coconut source)

    reason = (ConnectionIsClosed() if err is None else err)  #301 (line in Coconut source)
    last = unIO(readTVarIO(ctx.table)).theirGoAway  #302 (line in Coconut source)
    if (isinstance)(last, Just) and isNormal(ctx, reason):  #303 (line in Coconut source)
        # the server has said that it goes away, and what it still had to say;
        #  whatever the action does with that isn't up to the connection
        unIO(atomically(closeUnprocessed(ctx, last.x)))  #306 (line in Coconut source)
        unIO(atomically(endStreams(ctx, reason)))  #307 (line in Coconut source)
        farewell(ctx, NoError, b"no error")  #308 (line in Coconut source)
        return _coconut_tail_call_of(_result)(unIO(atomically((orElse)(_outcome(outcome), _given_up(ctx)))))  #309 (line in Coconut source)
    raise failure(ctx, reason)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conclude)  #294 (line in Coconut source)


@do  #313 (line in Coconut source)
@_coconut_lazy_annotated  #314 (line in Coconut source)
async def _outcome(outcome: Outcome) -> STM[Either[BaseException, T.Any]]:  #314 (line in Coconut source)
    result = await readTVar(outcome)  #315 (line in Coconut source)
    return STM.__pure__(result.x) if (isinstance)(result, Just) else STM.__empty__()  #316 (line in Coconut source)



@_coconut_tco  #319 (line in Coconut source)
def _given_up(ctx: Context) -> STM[Either[BaseException, T.Any]]:  #319 (line in Coconut source)
    return _coconut_tail_call_of(ctx.giveUp.__bind__)(  #319 (line in Coconut source)
        lambda _: throwSTM(ConnectionIsClosed()))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given_up)  #319 (line in Coconut source)


def _result(result: Either[BaseException, T.Any]) -> T.Any:  #324 (line in Coconut source)
    _coconut_case_match_to_2 = result  #325 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #326 (line in Coconut source)
    if TYPE_CHECKING:  #326 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #326 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #326 (line in Coconut source)
        x = _coconut.unmatched  #326 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #326 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #326 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #326 (line in Coconut source)
            _coconut_case_match_check_2 = True  #326 (line in Coconut source)
    if _coconut_case_match_check_2:  #326 (line in Coconut source)
        x = _coconut_match_set_name_x  #326 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #326 (line in Coconut source)
        return x  #327 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #328 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #328 (line in Coconut source)
            err = _coconut.unmatched  #328 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #328 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #328 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_10[0]  #328 (line in Coconut source)
                _coconut_case_match_check_2 = True  #328 (line in Coconut source)
        if _coconut_case_match_check_2:  #328 (line in Coconut source)
            err = _coconut_match_set_name_err  #328 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #328 (line in Coconut source)
            raise err  #329 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #325 (line in Coconut source)
        if TYPE_CHECKING:  #325 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #325 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #325 (line in Coconut source)
                _coconut.match_already_handled()  #325 (line in Coconut source)
            else:  #325 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #325 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #325 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #324 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def run(cconfig: ClientConfig, config: Config, client: Client[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #332 (line in Coconut source)
    """
    run :: ClientConfig -> Config -> Client a -> IO a
    -- makes requests on a connection
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run(cconfig, config, client, STM.__empty__()))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #332 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def _run(  #340 (line in Coconut source)
    cconfig: ClientConfig,  #341 (line in Coconut source)
    config: Config,  #342 (line in Coconut source)
    client: Client[_coconut_typevar_A_1],  #343 (line in Coconut source)
    giveUp: STM[T.Any]) -> _coconut_typevar_A_1:  #344 (line in Coconut source)
    ctx = _new_context(cconfig, config, giveUp)  #346 (line in Coconut source)
    return _coconut_tail_call_of(_running)(  #347 (line in Coconut source)
        ctx,  #348 (line in Coconut source)
        # (begun in its own thread, since it can be a function that does things)
        IO(lambda: client(_coconut_partial(_request, ctx, cconfig), _aux(ctx))).__bind__(ident))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #340 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #355 (line in Coconut source)

@do  #354 (line in Coconut source)
@_coconut_lazy_annotated  #355 (line in Coconut source)
async def runWith(  #355 (line in Coconut source)
    cconfig: ClientConfig,  #356 (line in Coconut source)
    config: Config,  #357 (line in Coconut source)
    client: Client[_coconut_typevar_A_2],  #358 (line in Coconut source)
    giveUp: STM[_coconut_typevar_G_0]  #359 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_G_0, _coconut_typevar_A_2]]:  #360 (line in Coconut source)
    """
    runWith :: ClientConfig -> Config -> Client a -> STM g -> IO (Either g a)
    -- until the STM doesn't retry any more
    """  #364 (line in Coconut source)
    result = await try_(IO(lambda: _run(cconfig, config, client, giveUp)))  #365 (line in Coconut source)
    _coconut_case_match_to_3 = result  #366 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #367 (line in Coconut source)
    if TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #367 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #367 (line in Coconut source)
        x = _coconut.unmatched  #367 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #367 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #367 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #367 (line in Coconut source)
            _coconut_case_match_check_3 = True  #367 (line in Coconut source)
    if _coconut_case_match_check_3:  #367 (line in Coconut source)
        x = _coconut_match_set_name_x  #367 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #367 (line in Coconut source)
        return IO.__pure__(Right(x))  #368 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #369 (line in Coconut source)
        if TYPE_CHECKING:  #369 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #369 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #369 (line in Coconut source)
            err = _coconut.unmatched  #369 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #369 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #369 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #369 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_12[0]  #369 (line in Coconut source)
                _coconut_case_match_check_3 = True  #369 (line in Coconut source)
        if _coconut_case_match_check_3:  #369 (line in Coconut source)
            err = _coconut_match_set_name_err  #369 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #369 (line in Coconut source)
            why = await atomically((orElse)(giveUp.__fmap__(Left), STM.__pure__(None)))  #370 (line in Coconut source)
            return IO(lambda: _result(Left(err))) if why is None else IO.__pure__(why)  #371 (line in Coconut source)


    # Dealing with streams:


    if _coconut_case_match_check_3 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #366 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #366 (line in Coconut source)
                _coconut.match_already_handled()  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #366 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #366 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #366 (line in Coconut source)


class ClientIO(_coconut.NamedTuple("ClientIO", [("cioMySockAddr", 'T.Any'), ("cioPeerSockAddr", 'T.Any'), ("cioWriteRequest", '_coconut.typing.Callable[[Request], IO[(_coconut.typing.Tuple[StreamId, Stream])]]'), ("cioReadResponse", '_coconut.typing.Callable[[Stream], IO[Response]]'), ("cioWriteBytes", '_coconut.typing.Callable[[bytes], IO[Unit]]'), ("cioCreateStream", 'IO[(_coconut.typing.Tuple[StreamId, Stream])]')])):  #377 (line in Coconut source)
    """
    data ClientIO = ClientIO {
        cioMySockAddr :: SockAddr,
        cioPeerSockAddr :: SockAddr,
        cioWriteRequest :: Request -> IO (StreamId, Stream),
        cioReadResponse :: Stream -> IO Response,
        cioWriteBytes :: ByteString -> IO (),   -- frames of one's own
        cioCreateStream :: IO (StreamId, Stream)
    }
    """  #394 (line in Coconut source)


    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('cioMySockAddr', 'cioPeerSockAddr', 'cioWriteRequest', 'cioReadResponse', 'cioWriteBytes', 'cioCreateStream')  #377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        cioMySockAddr: T.Any  #377 (line in Coconut source)
        cioPeerSockAddr: T.Any  #377 (line in Coconut source)
        cioWriteRequest: _coconut.typing.Callable[[Request], IO[(_coconut.typing.Tuple[StreamId, Stream])]]  #377 (line in Coconut source)
        cioReadResponse: _coconut.typing.Callable[[Stream], IO[Response]]  #377 (line in Coconut source)
        cioWriteBytes: _coconut.typing.Callable[[bytes], IO[Unit]]  #377 (line in Coconut source)
        cioCreateStream: IO[(_coconut.typing.Tuple[StreamId, Stream])]  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cioMySockAddr, cioPeerSockAddr, cioWriteRequest, cioReadResponse, cioWriteBytes, cioCreateStream,) = _coconut.data_field_getters(6)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cioMySockAddr', 'cioPeerSockAddr', 'cioWriteRequest', 'cioReadResponse', 'cioWriteBytes', 'cioCreateStream'))  #377 (line in Coconut source)

@do  #397 (line in Coconut source)
@_coconut_lazy_annotated  #398 (line in Coconut source)
async def _created(ctx: Context) -> STM[(_coconut.typing.Tuple[StreamId, Stream])]:  #398 (line in Coconut source)
    sid = await _claimed(ctx)  #399 (line in Coconut source)
    return openStream(ctx, sid, True, True).__fmap__(lambda stream: (sid, stream))  #400 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def runIO(  #403 (line in Coconut source)
    cconfig: ClientConfig,  #404 (line in Coconut source)
    config: Config,  #405 (line in Coconut source)
    action: _coconut.typing.Callable[[ClientIO], IO[IO[_coconut_typevar_A_3]]]  #406 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #407 (line in Coconut source)
    """
    runIO :: ClientConfig -> Config -> (ClientIO -> IO (IO a)) -> IO a
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_io(cconfig, config, action))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #403 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def _run_io(  #414 (line in Coconut source)
    cconfig: ClientConfig,  #415 (line in Coconut source)
    config: Config,  #416 (line in Coconut source)
    action: _coconut.typing.Callable[[ClientIO], IO[IO[_coconut_typevar_A_4]]]) -> _coconut_typevar_A_4:  #417 (line in Coconut source)
    ctx = _new_context(cconfig, config, STM.__empty__())  #419 (line in Coconut source)
    main = unIO(action(ClientIO(  #420 (line in Coconut source)
        config.confMySockAddr,  #421 (line in Coconut source)
        config.confPeerSockAddr,  #422 (line in Coconut source)
        lambda req: _asked(ctx, cconfig, req).__fmap__(  #423 (line in Coconut source)
            lambda stream: (stream.streamNumber, stream)),  #424 (line in Coconut source)
        getResponse,  #426 (line in Coconut source)
        lambda data: atomically(control(ctx, data)),  #427 (line in Coconut source)
        atomically(_created(ctx)))))  #428 (line in Coconut source)
    return _coconut_tail_call_of(_running)(ctx, main)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_io)  #414 (line in Coconut source)


__all__ = [  #433 (line in Coconut source)
    "ClientConfig",  #434 (line in Coconut source)
    "ClientIO",  #435 (line in Coconut source)
    "defaultClientConfig",  #436 (line in Coconut source)
    "run",  #437 (line in Coconut source)
    "runIO",  #438 (line in Coconut source)
    "runWith",  #439 (line in Coconut source)
    "Stream"]  #440 (line in Coconut source)
