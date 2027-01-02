#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x57ae6cdf

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/JSONRPC/Interface.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.JSONRPC.Interface: sessions of JSON-RPC, over anything that carries
bytes both ways. Both ends can send requests and answer them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import json as _json  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #17 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #17 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import TBMChan  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import closeTBMChan  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import newTBMChan  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import readTBMChan  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBMChan import writeTBMChan  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  #25 (line in Coconut source)
from prelude.Control.Exception import finally_  #31 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #32 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #32 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #32 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #32 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #35 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ask  #35 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #35 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #35 (line in Coconut source)
from prelude.Data.Aeson import Array  #36 (line in Coconut source)
from prelude.Data.Aeson import Object  #36 (line in Coconut source)
from prelude.Data.Aeson import String  #36 (line in Coconut source)
from prelude.Data.Aeson import Value  #36 (line in Coconut source)
from prelude.Data.Aeson import encode  #36 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #36 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #36 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #39 (line in Coconut source)
from prelude.Data.Conduit import await_  #39 (line in Coconut source)
from prelude.Data.Conduit import fuse  #39 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #39 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #40 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #41 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #41 (line in Coconut source)
from prelude.Data.Maybe import isJust  #41 (line in Coconut source)
from prelude.Network.JSONRPC.Data import AnyBatchRequest  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import AnyBatchResponse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import AnyErrorObj  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import AnyRequest  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import AnyResponse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import BatchRequest  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import BatchResponse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import Id  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import IdInt  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import Message  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import MsgBatch  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import MsgRequest  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import MsgResponse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import OrphanError  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import Request  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import Response  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import ResponseError  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import SingleRequest  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import SingleResponse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import Ver  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import buildRequest  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import buildResponse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import errorInvalid  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import errorMethod  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import errorParse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import fromResponse  #42 (line in Coconut source)
from prelude.Network.JSONRPC.Data import requestIsNotif  #42 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPClient  #71 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPServer  #71 (line in Coconut source)
from prelude.Network.Socket import Socket  #72 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #73 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #73 (line in Coconut source)
from prelude.typevars import TypeForm  #74 (line in Coconut source)

# Sessions:


#: type SentRequests = HashMap Id (TMVar (Maybe Response))
if TYPE_CHECKING:  #80 (line in Coconut source)
    SentRequests = _coconut.TypeAliasType("SentRequests", 'T.Mapping[Id, TMVar[Maybe[AnyResponse]]]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    SentRequests = _coconut_type_alias('SentRequests', 'T.Mapping[Id, TMVar[Maybe[AnyResponse]]]', _coconut.globals())  #80 (line in Coconut source)



class Session(_coconut.NamedTuple("Session", [("inCh", 'TBMChan[Either[AnyResponse, Value]]'), ("outCh", 'TBMChan[Message]'), ("reqCh", 'Maybe[TBMChan[AnyBatchRequest]]'), ("lastId", 'TVar[Id]'), ("sentReqs", 'TVar[SentRequests]'), ("rpcVer", 'Ver'), ("dead", 'TVar[bool]')])):  #83 (line in Coconut source)
    """
    data Session = Session {inCh :: TBMChan (Either Response Value), outCh :: TBMChan Message, reqCh :: Maybe (TBMChan BatchRequest), lastId :: TVar Id, sentReqs :: TVar SentRequests, rpcVer :: Ver, dead :: TVar Bool}
    """  #94 (line in Coconut source)


    #: type JSONRPCT = ReaderT Session
    #: -- what's done in a session (over IO)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('inCh', 'outCh', 'reqCh', 'lastId', 'sentReqs', 'rpcVer', 'dead')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        inCh: TBMChan[Either[AnyResponse, Value]]  #83 (line in Coconut source)
        outCh: TBMChan[Message]  #83 (line in Coconut source)
        reqCh: Maybe[TBMChan[AnyBatchRequest]]  #83 (line in Coconut source)
        lastId: TVar[Id]  #83 (line in Coconut source)
        sentReqs: TVar[SentRequests]  #83 (line in Coconut source)
        rpcVer: Ver  #83 (line in Coconut source)
        dead: TVar[bool]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inCh, outCh, reqCh, lastId, sentReqs, rpcVer, dead,) = _coconut.data_field_getters(7)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inCh', 'outCh', 'reqCh', 'lastId', 'sentReqs', 'rpcVer', 'dead'))  #83 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #99 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    JSONRPC = _coconut.TypeAliasType("JSONRPC", 'ReaderT[Session, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    JSONRPC = _coconut_type_alias('JSONRPC', 'ReaderT[Session, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #99 (line in Coconut source)



@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def initSession(ver: Ver, ignore: bool) -> STM[Session]:  #103 (line in Coconut source)
    """
    initSession :: Ver -> Bool -> STM Session
    -- to ignore requests means to answer that there aren't any methods
    """  #107 (line in Coconut source)
    return pure(Session(  #108 (line in Coconut source)
        await newTBMChan(128),  #109 (line in Coconut source)
        await newTBMChan(128),  #110 (line in Coconut source)
        nothing if ignore else Just(await newTBMChan(128)),  #111 (line in Coconut source)
        await newTVar(IdInt(0)),  #112 (line in Coconut source)
        await newTVar(frozendict()),  #113 (line in Coconut source)
        ver,  #114 (line in Coconut source)
        await newTVar(False)))  #115 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def _in_session(run: _coconut.typing.Callable[[Session], STM[_coconut_typevar_A_1]]) -> JSONRPC[_coconut_typevar_A_1]:  #119 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(_coconut_base_compose(run, (atomically, 0, False)))  #120 (line in Coconut source)


# Messages in bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_session)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def encodeConduit() -> ConduitT[T.Any, bytes, Unit]:  #126 (line in Coconut source)
    """
    encodeConduit :: (ToJSON j, MonadLogger m) => ConduitT j ByteString m ()
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_C.map)(encode)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeConduit)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def decodeConduit(ver: Ver) -> ConduitT[bytes, Either[AnyResponse, Value], Unit]:  #133 (line in Coconut source)
    """
    decodeConduit :: MonadLogger m => Ver -> ConduitT ByteString (Either Response Value) m ()
    -- JSON values from bytes in any pieces, with or without anything between
    --  them, and what to answer where there's something else
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_decoding)(ver, _Unread(b"", 0, False, 0))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeConduit)  #133 (line in Coconut source)


class _Unread(_coconut.NamedTuple("_Unread", [("buffer", 'bytes'), ("depth", 'int'), ("quoted", 'bool'), ("tried", 'int')])):  #142 (line in Coconut source)
    """
    What has arrived of a value: how many brackets are open at the end of it,
    whether that's inside of a string, and how much of it there was when it was
    last parsed.
    """  #147 (line in Coconut source)


    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('buffer', 'depth', 'quoted', 'tried')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        buffer: bytes  #142 (line in Coconut source)
        depth: int  #142 (line in Coconut source)
        quoted: bool  #142 (line in Coconut source)
        tried: int  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (buffer, depth, quoted, tried,) = _coconut.data_field_getters(4)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('buffer', 'depth', 'quoted', 'tried'))  #142 (line in Coconut source)

@do  #150 (line in Coconut source)
@_coconut_lazy_annotated  #151 (line in Coconut source)
async def _decoding(ver: Ver, unread: _Unread) -> ConduitT[bytes, T.Any, Unit]:  #151 (line in Coconut source)
    _coconut_case_match_to_0 = await await_  #152 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #153 (line in Coconut source)
        _coconut_match_set_name_piece = _coconut.unmatched  #153 (line in Coconut source)
        piece = _coconut.unmatched  #153 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #153 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #153 (line in Coconut source)
            _coconut_match_set_name_piece = _coconut_match_temp_0[0]  #153 (line in Coconut source)
            _coconut_case_match_check_0 = True  #153 (line in Coconut source)
    if _coconut_case_match_check_0:  #153 (line in Coconut source)
        piece = _coconut_match_set_name_piece  #153 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
        more, found = _values(ver, _with_piece(unread, piece), False)  #154 (line in Coconut source)
        await _C.yieldMany(found)  #155 (line in Coconut source)
        return _decoding(ver, more)  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #157 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #157 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #157 (line in Coconut source)
                _coconut_case_match_check_0 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
            return _C.yieldMany(_values(ver, unread, True)[1])  #158 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #152 (line in Coconut source)
                _coconut.match_already_handled()  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #152 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #152 (line in Coconut source)


_MARKS = _re.compile(br'\\.|["{}\[\]]', _re.DOTALL)  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _with_piece(unread: _Unread, piece: bytes) -> _Unread:  #164 (line in Coconut source)
    # (a backslash at the end of the last piece belongs to the next one)
    _coconut_where_escaped_0 = (len(unread.buffer) - len(unread.buffer.rstrip(b"\\"))) % 2 == 1  #171 (line in Coconut source)
    _coconut_where_depth_0, _coconut_where_quoted_0 = reduce(  #172 (line in Coconut source)
        _after_mark,  #173 (line in Coconut source)
        _MARKS.findall(piece, 1 if _coconut_where_escaped_0 else 0),  #174 (line in Coconut source)
        (unread.depth, unread.quoted))  #175 (line in Coconut source)


    return _coconut_tail_call_of(unread._replace)(  #166 (line in Coconut source)
        buffer=unread.buffer + piece,  #167 (line in Coconut source)
        depth=  #168 (line in Coconut source)
        _coconut_where_depth_0, quoted=_coconut_where_quoted_0)  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_piece)  #164 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    def _after_mark(state: (_coconut.typing.Tuple[int, bool]), mark: bytes) -> (_coconut.typing.Tuple[int, bool]):  #179 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #181 (line in Coconut source)
        _coconut_case_item_0 = state  #181 (line in Coconut source)
        if _coconut.bool():  #181 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #181 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #181 (line in Coconut source)
            _coconut_case_depth_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #181 (line in Coconut source)
            quoted = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #181 (line in Coconut source)
            return (_coconut_case_depth_0, not quoted)  #181 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #182 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and _coconut.len(state) == 2 and _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_item_1 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.bool) and _coconut_case_item_1 is False  #182 (line in Coconut source)
            _coconut_case_depth_1 = state[0]  # pyright: ignore[reportGeneralTypeIssues]  #182 (line in Coconut source)
            return (_coconut_case_depth_1 + {b"{": 1, b"[": 1, b"}": -1, b"]": -1}.get(mark, 0),  #183 (line in Coconut source)
                False)  #184 (line in Coconut source)
        return state  #186 (line in Coconut source)


#: How much there can be of a value that's parsed whenever there's more of it.
else:  #179 (line in Coconut source)
    @_coconut_match_params('0 state, mark', {"state": '(_coconut.typing.Tuple[int, bool])', "mark": 'bytes', "return": '(_coconut.typing.Tuple[int, bool])'})  #179 (line in Coconut source)
    def _after_mark(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 2:  #181 (line in Coconut source)
                if _coconut_match_args[1] == b'"':  #181 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #181 (line in Coconut source)
                        _coconut_match_set_name_depth = _coconut_match_temp_2[0]  #181 (line in Coconut source)
                        _coconut_match_set_name_quoted = _coconut_match_temp_2[1]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #181 (line in Coconut source)
                quoted = _coconut_match_set_name_quoted  #181 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #181 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((depth, quoted), ==b\'"\')\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #181 (line in Coconut source)

                return (depth, not quoted)  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("mark" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("mark")  #182 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2) and (_coconut_match_temp_3[1] is False):  #182 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_3[0]  #182 (line in Coconut source)
                    _coconut_match_set_name_mark = _coconut_match_temp_4  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #182 (line in Coconut source)
                mark = _coconut_match_set_name_mark  #182 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #182 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((depth, False), mark)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)

                return (depth + {b"{": 1, b"[": 1, b"}": -1, b"]": -1}.get(mark, 0),  #183 (line in Coconut source)
                    False)  #184 (line in Coconut source)

        if not _coconut_match_check_0:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)
                state = _coconut_match_set_name_state  #186 (line in Coconut source)

                return state  #186 (line in Coconut source)




        if _coconut_match_check_0 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_mark', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)




_SMALL = 1 << 16  #190 (line in Coconut source)


def _values(  #193 (line in Coconut source)
    ver: Ver,  #194 (line in Coconut source)
    unread: _Unread,  #195 (line in Coconut source)
    ended: bool) -> (  #196 (line in Coconut source)
    _coconut.typing.Tuple[_Unread, T.List[Either[AnyResponse, Value]]]):  #197 (line in Coconut source)
    """What values there are in what's unread, and what's left after them."""  #198 (line in Coconut source)
    size = len(unread.buffer)  #199 (line in Coconut source)
    # (one that isn't all there is only tried again now and then, if it's long)
    if not (  #201 (line in Coconut source)
        ended  #202 (line in Coconut source)
        or unread.depth <= 0 and not unread.quoted  #203 (line in Coconut source)
        or size < _SMALL  #204 (line in Coconut source)
        or size >= 2 * unread.tried):  #205 (line in Coconut source)
        return (unread, [])  #207 (line in Coconut source)
    text = unread.buffer.decode("utf-8", "surrogateescape")  #208 (line in Coconut source)
    start, found = _all_values(ver, text, 0, [], ended)  #209 (line in Coconut source)
    rest = text[start:].encode("utf-8", "surrogateescape")  #210 (line in Coconut source)
    return (  #211 (line in Coconut source)
        (unread._replace(tried=size), found)  #212 (line in Coconut source)
        if len(rest) == size  #213 (line in Coconut source)
        else (_with_piece(_Unread(b"", 0, False, 0), rest), found))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #193 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _all_values(  #218 (line in Coconut source)
    ver: Ver,  #219 (line in Coconut source)
    text: str,  #220 (line in Coconut source)
    start: int,  #221 (line in Coconut source)
    found: T.List[T.Any],  #222 (line in Coconut source)
    ended: bool) -> (  #223 (line in Coconut source)
    _coconut.typing.Tuple[int, T.List[T.Any]]):  #224 (line in Coconut source)
    while True:  #218 (line in Coconut source)
        begin = start + len(text[start:]) - len(text[start:].lstrip(" \t\r\n"))  #225 (line in Coconut source)
        if begin == len(text):  #226 (line in Coconut source)
            return (begin, found)  #227 (line in Coconut source)
        got = safe_call(_json.JSONDecoder().raw_decode, text, begin)  #228 (line in Coconut source)
        if got.error is None:  #229 (line in Coconut source)
            _, end = T.cast(T.Any, got.result)  #230 (line in Coconut source)
            if end == len(text) and not ended and text[begin] in "-0123456789":  #231 (line in Coconut source)
                # (there could be more of a number)
                return (begin, found)  #233 (line in Coconut source)
            raw = text[begin:end].encode("utf-8", "surrogateescape")  #234 (line in Coconut source)
            value = either(  #235 (line in Coconut source)
                const(Left(OrphanError(ver, errorParse(raw)))),  #236 (line in Coconut source)
                Right,  #237 (line in Coconut source)
                eitherDecode(Value, raw))  #238 (line in Coconut source)
            try:  #240 (line in Coconut source)
                _coconut_tre_check_0 = _all_values is _coconut_recursive_func_0  #240 (line in Coconut source)
            except _coconut.NameError:  #240 (line in Coconut source)
                _coconut_tre_check_0 = False  #240 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #240 (line in Coconut source)
                (ver, text, start, found, ended,) = (ver, text, end, [*found, value], ended,)  #240 (line in Coconut source)
                continue  #240 (line in Coconut source)
            else:  #240 (line in Coconut source)
                return _coconut_tail_call_of(_all_values)(ver, text, end, [*found, value], ended)  #240 (line in Coconut source)

        if not ended and _is_unfinished(T.cast(T.Any, got.error), text):  #241 (line in Coconut source)
            return (begin, found)  #242 (line in Coconut source)
        # (there's no telling where the next value would start)
        problem = errorParse(text[begin:].encode("utf-8", "surrogateescape"))  #244 (line in Coconut source)
        return (len(text), [*found, Left(OrphanError(ver, problem))])  #245 (line in Coconut source)
        return None  #218 (line in Coconut source)


_coconut_recursive_func_0 = _all_values  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_values)  #218 (line in Coconut source)


_PART_OF_ONE = _re.compile(  #248 (line in Coconut source)
    r"-?\d*(\.\d*)?([eE][+-]?\d*)?|t(ru?)?|f(a(ls?)?)?|n(ul?)?")  #249 (line in Coconut source)


def _is_unfinished(err: T.Any, text: str) -> bool:  #253 (line in Coconut source)
    """Whether something's only wrong because the rest of it isn't there yet."""  #254 (line in Coconut source)
    return (  #255 (line in Coconut source)
        (isinstance)(err, _json.JSONDecodeError)  #256 (line in Coconut source)
        and (  #257 (line in Coconut source)
            err.pos >= len(text)  #258 (line in Coconut source)
            or err.msg.startswith("Unterminated string")  #259 (line in Coconut source)
            or _PART_OF_ONE.fullmatch(text, err.pos) is not None  #260 (line in Coconut source)
            or "escape" in err.msg and len(text) - err.pos < 7 and '"' not in text[  #261 (line in Coconut source)
                err.pos:]))  #262 (line in Coconut source)


# What comes in:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unfinished)  #253 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def processIncoming() -> JSONRPC[Unit]:  #271 (line in Coconut source)
    """
    processIncoming :: (Functor m, MonadLoggerIO m) => JSONRPCT m ()
    -- until there's no more
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_in_session(_process_next).__bind__)(  #276 (line in Coconut source)
        lambda more: processIncoming() if more else pure(()))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processIncoming)  #271 (line in Coconut source)


@do  #281 (line in Coconut source)
@_coconut_lazy_annotated  #282 (line in Coconut source)
async def _process_next(qs: Session) -> STM[bool]:  #282 (line in Coconut source)
    """Sees to the next value that has come in, if there are any more."""  #283 (line in Coconut source)
    _coconut_case_match_to_1 = await readTBMChan(qs.inCh)  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_temp_6 = _coconut_sentinel  #285 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #285 (line in Coconut source)
    if TYPE_CHECKING:  #285 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #285 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #285 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #285 (line in Coconut source)
            _coconut_case_match_check_1 = True  #285 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #285 (line in Coconut source)
        await _hang_up(qs)  #286 (line in Coconut source)
        return pure(False)  #287 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #288 (line in Coconut source)
        if not TYPE_CHECKING:  #288 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #288 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #288 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut.unmatched  #288 (line in Coconut source)
                problem = _coconut.unmatched  #288 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #288 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #288 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_5[0]  #288 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #288 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Left, 'Left', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #288 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_9[0]  #288 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_case_match_check_1:  #288 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #288 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #288 (line in Coconut source)
            await writeTBMChan(qs.outCh, MsgResponse(problem))  #289 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #290 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #290 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut.unmatched  #290 (line in Coconut source)
                elems = _coconut.unmatched  #290 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #290 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #290 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #290 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10[0]  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #290 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #290 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_6[0]  #290 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #290 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Array, 'Array', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #290 (line in Coconut source)
                                    _coconut_match_set_name_elems = _coconut_match_temp_13[0]  #290 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #290 (line in Coconut source)
            if _coconut_case_match_check_1:  #290 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #290 (line in Coconut source)
            if _coconut_case_match_check_1 and not (elems):  #290 (line in Coconut source)
                _coconut_case_match_check_1 = False  #290 (line in Coconut source)
                if not TYPE_CHECKING:  #290 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #290 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                assert elems  #290 (line in Coconut source)
            await _batch(qs, [x for v in elems for x in await _process(qs, v)])  #291 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #292 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #292 (line in Coconut source)
                _coconut_match_set_name_v = _coconut.unmatched  #292 (line in Coconut source)
                v = _coconut.unmatched  #292 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #292 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #292 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #292 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14[0]  #292 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_6 is _coconut_match_temp_15 or _coconut.isinstance(_coconut_match_temp_15, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #292 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #292 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #292 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_16[0]  #292 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #292 (line in Coconut source)
            if _coconut_case_match_check_1:  #292 (line in Coconut source)
                v = _coconut_match_set_name_v  #292 (line in Coconut source)
            if _coconut_case_match_check_1 and not ((isinstance)(v, Object)):  #292 (line in Coconut source)
                _coconut_case_match_check_1 = False  #292 (line in Coconut source)
                if not TYPE_CHECKING:  #292 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #292 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                assert (isinstance)(v, Object)  #292 (line in Coconut source)
            await mapM_(_coconut_partial(_single, qs), await _process(qs, v))  #293 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #294 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #294 (line in Coconut source)
            if TYPE_CHECKING:  #294 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #294 (line in Coconut source)
                _coconut_match_set_name_v = _coconut.unmatched  #294 (line in Coconut source)
                v = _coconut.unmatched  #294 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #294 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #294 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #294 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[0]  #294 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_6 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #294 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #294 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #294 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_19[0]  #294 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_case_match_check_1:  #294 (line in Coconut source)
                v = _coconut_match_set_name_v  #294 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #294 (line in Coconut source)
            await writeTBMChan(  #295 (line in Coconut source)
                qs.outCh, MsgResponse(OrphanError(qs.rpcVer, errorInvalid(v))))  #296 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            v = _coconut_sentinel  #284 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #284 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #284 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #284 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #284 (line in Coconut source)
                    _coconut.match_already_handled()  #284 (line in Coconut source)
                else:  #284 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #284 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #284 (line in Coconut source)
            else:  #284 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #284 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #284 (line in Coconut source)

    return pure(True)  #298 (line in Coconut source)



@do  #301 (line in Coconut source)
@_coconut_lazy_annotated  #302 (line in Coconut source)
async def _hang_up(qs: Session) -> STM[Unit]:  #302 (line in Coconut source)
    """
    Nothing else will come in, so whoever's waiting for a response doesn't get
    one. (Haskell closes what goes out too, but requests that did come in can
    still be answered: the other end may only have finished sending.)
    """  #307 (line in Coconut source)
    sent = await readTVar(qs.sentReqs)  #308 (line in Coconut source)
    await maybe(pure(()), closeTBMChan, qs.reqCh)  #309 (line in Coconut source)
    await writeTVar(qs.dead, True)  #310 (line in Coconut source)
    return mapM_(_coconut_complex_partial(putTMVar, {1: nothing}, 2, ()), list(sent.values()))  #311 (line in Coconut source)



if TYPE_CHECKING:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    def _single(qs: Session, x: Either[Message, AnyRequest]) -> STM[Unit]:  #314 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #314 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #314 (line in Coconut source)
                pass  #314 (line in Coconut source)
            else:  #314 (line in Coconut source)
                _coconut.match_must_be_total(x)  #314 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #316 (line in Coconut source)
            req = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #316 (line in Coconut source)
            return _to_requests(qs, SingleRequest(req))  #316 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #317 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #317 (line in Coconut source)
            return writeTBMChan(qs.outCh, message)  #317 (line in Coconut source)


        raise _coconut.NotImplementedError  #314 (line in Coconut source)
else:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    @_coconut_match_params('2 qs, x', {"qs": 'Session', "x": 'Either[Message, AnyRequest]', "return": 'STM[Unit]'})  #314 (line in Coconut source)
    def _single(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #314 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
        if not _coconut_match_check_1:  #316 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("qs" not in _coconut_match_kwargs):  #316 (line in Coconut source)
                _coconut_match_set_name_qs = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #316 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Right, 'Right', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_21[0]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_1 = True  #316 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #316 (line in Coconut source)
                        _coconut_match_check_1 = None  #316 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, Right, 'Right', 1, ())  #316 (line in Coconut source)
            if _coconut_match_check_1:  #316 (line in Coconut source)
                qs = _coconut_match_set_name_qs  #316 (line in Coconut source)
                req = _coconut_match_set_name_req  #316 (line in Coconut source)

                return _coconut_tail_call_of(_to_requests)(qs, SingleRequest(req))  #316 (line in Coconut source)

        if not _coconut_match_check_1:  #317 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("qs" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_qs = _coconut_match_args[0]  #317 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #317 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Left, 'Left', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_23[0]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_1 = True  #317 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #317 (line in Coconut source)
                        _coconut_match_check_1 = None  #317 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, Left, 'Left', 1, ())  #317 (line in Coconut source)
            if _coconut_match_check_1:  #317 (line in Coconut source)
                qs = _coconut_match_set_name_qs  #317 (line in Coconut source)
                message = _coconut_match_set_name_message  #317 (line in Coconut source)

                return _coconut_tail_call_of(writeTBMChan)(qs.outCh, message)  #317 (line in Coconut source)



        if not _coconut_match_check_1:  #314 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _single', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #314 (line in Coconut source)




@_coconut_tco  #320 (line in Coconut source)
def _to_requests(qs: Session, batch: AnyBatchRequest) -> STM[Unit]:  #320 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(pure(()), _coconut_complex_partial(writeTBMChan, {1: batch}, 2, ()), qs.reqCh)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_requests)  #320 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _batch(qs: Session, xs: _coconut.typing.Sequence[Either[Message, AnyRequest]]) -> STM[Unit]:  #324 (line in Coconut source)
    requests = [x.x for x in xs if (isinstance)(x, Right)]  #325 (line in Coconut source)
    answers = [x.x for x in xs if (isinstance)(x, Left)]  #326 (line in Coconut source)
    # (Haskell only sends what was wrong if there isn't a request among them)
    return _coconut_tail_call_of((seqM))((  #328 (line in Coconut source)
        _to_requests(qs, BatchRequest(requests)) if requests else pure(())), (  #329 (line in Coconut source)
        writeTBMChan(qs.outCh, MsgBatch(answers)) if answers else pure(())))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batch)  #324 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def _process(qs: Session, v: Value) -> STM[T.List[Either[Message, AnyRequest]]]:  #335 (line in Coconut source)
    """A request, if it is one and there's anyone to answer it, or what to say."""  #336 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #337 (line in Coconut source)
        lambda _: either(  #338 (line in Coconut source)
            lambda _: pure([  #339 (line in Coconut source)
                Left(MsgResponse(OrphanError(qs.rpcVer, errorInvalid(v)))),]),  #340 (line in Coconut source)
            lambda res: _responded(qs, res).__fmap__(const([])),  #342 (line in Coconut source)
            parseJSON(AnyResponse, v)),  #343 (line in Coconut source)
        lambda req: pure([Right(req),] if (isinstance)(qs.reqCh, Just) else _no_method(req)),  #345 (line in Coconut source)
        parseJSON(AnyRequest, v))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process)  #335 (line in Coconut source)


if TYPE_CHECKING:  #350 (line in Coconut source)
    def _no_method(req: AnyRequest) -> T.List[Either[Message, AnyRequest]]:  #350 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Request, 'Request', 4)  # type: _coconut_matched_fields  #352 (line in Coconut source)
        if _coconut.isinstance(req, Request):  #352 (line in Coconut source)
            ver = _coconut.data_fields_tuple(_coconut.fields_of(Request)(req))[0]  #352 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Request)(req))[1]  #352 (line in Coconut source)
            id_ = _coconut.data_fields_tuple(_coconut.fields_of(Request)(req))[3]  #352 (line in Coconut source)
            return [Left(MsgResponse(ResponseError(ver, errorMethod(name), id_))),]  #353 (line in Coconut source)
        return []  #354 (line in Coconut source)


else:  #350 (line in Coconut source)
    @_coconut_match_params('1 req', {"req": 'AnyRequest', "return": 'T.List[Either[Message, AnyRequest]]'})  #350 (line in Coconut source)
    def _no_method(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #350 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #350 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #350 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #350 (line in Coconut source)
        if not _coconut_match_check_2:  #352 (line in Coconut source)
            if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #352 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Request if TYPE_CHECKING or _coconut_type(Request) is _coconut_type else _coconut_checkable(Request)):  #352 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Request, 'Request', 4)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #352 (line in Coconut source)
                        _coconut_match_set_name_ver = _coconut_match_temp_25[0]  #352 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[1]  #352 (line in Coconut source)
                        _coconut_match_set_name_id_ = _coconut_match_temp_25[3]  #352 (line in Coconut source)
                        if not _coconut_match_kwargs:  #352 (line in Coconut source)
                            _coconut_match_check_2 = True  #352 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #352 (line in Coconut source)
                        _coconut_match_check_2 = None  #352 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, Request, 'Request', 4, ())  #352 (line in Coconut source)
            if _coconut_match_check_2:  #352 (line in Coconut source)
                ver = _coconut_match_set_name_ver  #352 (line in Coconut source)
                name = _coconut_match_set_name_name  #352 (line in Coconut source)
                id_ = _coconut_match_set_name_id_  #352 (line in Coconut source)

                return [Left(MsgResponse(ResponseError(ver, errorMethod(name), id_))),]  #353 (line in Coconut source)

        if not _coconut_match_check_2:  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_2 = True  #354 (line in Coconut source)
            if _coconut_match_check_2:  #354 (line in Coconut source)

                return []  #354 (line in Coconut source)



        if not _coconut_match_check_2:  #350 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _no_method', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #350 (line in Coconut source)




if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _responded(qs: Session, res: AnyResponse) -> STM[Unit]:  #357 (line in Coconut source)
        """Gives a response to whoever's waiting for it, if anyone is."""  #357 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, OrphanError, 'OrphanError', 2)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        if _coconut.isinstance(res, OrphanError):  #360 (line in Coconut source)
            return pure(())  #360 (line in Coconut source)
        _coconut_where_id__0 = T.cast(T.Any, res).getResId  #368 (line in Coconut source)


        # What goes out:


        return readTVar(qs.sentReqs).__bind__(  #361 (line in Coconut source)
            lambda sent: pure(()) if _coconut_where_id__0 not in sent else (  #362 (line in Coconut source)
                (seqM)(  #365 (line in Coconut source)
                writeTVar(  #363 (line in Coconut source)
                    qs.sentReqs, frozendict({k: x for k, x in sent.items() if k != _coconut_where_id__0})),  #364 (line in Coconut source)
                putTMVar(sent[_coconut_where_id__0], Just(res)))))  #365 (line in Coconut source)

else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_match_params('0 qs, res', {"qs": 'Session', "res": 'AnyResponse', "return": 'STM[Unit]'})  #357 (line in Coconut source)
    def _responded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """Gives a response to whoever's waiting for it, if anyone is."""  #357 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        if not _coconut_match_check_3:  #360 (line in Coconut source)
            if _coconut_match_args_len == 2:  #360 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, OrphanError if TYPE_CHECKING or _coconut_type(OrphanError) is _coconut_type else _coconut_checkable(OrphanError)):  #360 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, OrphanError, 'OrphanError', 2)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_3 = True  #360 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #360 (line in Coconut source)
                        _coconut_match_check_3 = None  #360 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, OrphanError, 'OrphanError', 2, ())  #360 (line in Coconut source)
            if _coconut_match_check_3:  #360 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #360 (line in Coconut source)

        if not _coconut_match_check_3:  #361 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("qs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("qs")  #361 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #361 (line in Coconut source)
                _coconut_match_set_name_qs = _coconut_match_temp_28  #361 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_29  #361 (line in Coconut source)
                if not _coconut_match_kwargs:  #361 (line in Coconut source)
                    _coconut_match_check_3 = True  #361 (line in Coconut source)
            if _coconut_match_check_3:  #361 (line in Coconut source)
                qs = _coconut_match_set_name_qs  #361 (line in Coconut source)
                res = _coconut_match_set_name_res  #361 (line in Coconut source)

                _coconut_where_id__0 = T.cast(T.Any, res).getResId  #368 (line in Coconut source)





                return _coconut_tail_call_of(readTVar(qs.sentReqs).__bind__)(  #361 (line in Coconut source)
                    lambda sent: pure(()) if _coconut_where_id__0 not in sent else (  #362 (line in Coconut source)
                        (seqM)(  #365 (line in Coconut source)
                        writeTVar(  #363 (line in Coconut source)
                            qs.sentReqs, frozendict({k: x for k, x in sent.items() if k != _coconut_where_id__0})),  #364 (line in Coconut source)
                        putTMVar(sent[_coconut_where_id__0], Just(res)))))  #365 (line in Coconut source)


        if not _coconut_match_check_3:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _responded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #357 (line in Coconut source)




@_coconut_tco  #374 (line in Coconut source)
def sendMessage(message: Message) -> JSONRPC[Unit]:  #374 (line in Coconut source)
    """
    sendMessage :: MonadLoggerIO m => Message -> JSONRPCT m ()
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(_in_session)(lambda qs: writeTBMChan(qs.outCh, message))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMessage)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def sendResponse(res: AnyResponse) -> JSONRPC[Unit]:  #381 (line in Coconut source)
    """
    sendResponse :: MonadLoggerIO m => Response -> JSONRPCT m ()
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(sendMessage)(MsgResponse(res))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendResponse)  #381 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def sendBatchResponse(res: AnyBatchResponse) -> JSONRPC[Unit]:  #388 (line in Coconut source)
        """
    sendBatchResponse :: MonadLoggerIO m => BatchResponse -> JSONRPCT m ()
    """  #388 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #388 (line in Coconut source)
            if _coconut.isinstance(res, _coconut.unhandled_data_type(SingleResponse, 1)[0] or SingleResponse) or _coconut.isinstance(res, _coconut.unhandled_data_type(BatchResponse, 1)[0] or BatchResponse):  #388 (line in Coconut source)
                pass  #388 (line in Coconut source)
            else:  #388 (line in Coconut source)
                _coconut.match_must_be_total(res)  #388 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SingleResponse, 'SingleResponse', 1)  # type: _coconut_matched_fields  #393 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BatchResponse, 'BatchResponse', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
        if _coconut.isinstance(res, SingleResponse):  #393 (line in Coconut source)
            _coconut_case_res_0 = _coconut.data_fields_tuple(_coconut.fields_of(SingleResponse)(res))[0]  #393 (line in Coconut source)
            return sendResponse(_coconut_case_res_0)  #393 (line in Coconut source)
        if _coconut.isinstance(res, BatchResponse):  #394 (line in Coconut source)
            several = _coconut.data_fields_tuple(_coconut.fields_of(BatchResponse)(res))[0]  #394 (line in Coconut source)
            return sendMessage(MsgBatch(list(map(MsgResponse, several))))  #394 (line in Coconut source)


        raise _coconut.NotImplementedError  #388 (line in Coconut source)
else:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    @_coconut_match_params('1 res', {"res": 'AnyBatchResponse', "return": 'JSONRPC[Unit]'})  #388 (line in Coconut source)
    def sendBatchResponse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
        """
    sendBatchResponse :: MonadLoggerIO m => BatchResponse -> JSONRPCT m ()
    """  #388 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        if not _coconut_match_check_4:  #393 (line in Coconut source)
            if _coconut_match_args_len == 1:  #393 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SingleResponse if TYPE_CHECKING or _coconut_type(SingleResponse) is _coconut_type else _coconut_checkable(SingleResponse)):  #393 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, SingleResponse, 'SingleResponse', 1)  # type: _coconut_matched_fields  #393 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #393 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_31[0]  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_4 = True  #393 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #393 (line in Coconut source)
                        _coconut_match_check_4 = None  #393 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_30, SingleResponse, 'SingleResponse', 1, ())  #393 (line in Coconut source)
            if _coconut_match_check_4:  #393 (line in Coconut source)
                res = _coconut_match_set_name_res  #393 (line in Coconut source)

                return _coconut_tail_call_of(sendResponse)(res)  #393 (line in Coconut source)

        if not _coconut_match_check_4:  #394 (line in Coconut source)
            if _coconut_match_args_len == 1:  #394 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, BatchResponse if TYPE_CHECKING or _coconut_type(BatchResponse) is _coconut_type else _coconut_checkable(BatchResponse)):  #394 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, BatchResponse, 'BatchResponse', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_several = _coconut_match_temp_33[0]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_4 = True  #394 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #394 (line in Coconut source)
                        _coconut_match_check_4 = None  #394 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, BatchResponse, 'BatchResponse', 1, ())  #394 (line in Coconut source)
            if _coconut_match_check_4:  #394 (line in Coconut source)
                several = _coconut_match_set_name_several  #394 (line in Coconut source)

                return _coconut_tail_call_of(sendMessage)(MsgBatch(list(map(MsgResponse, several))))  #394 (line in Coconut source)



        if not _coconut_match_check_4:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sendBatchResponse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #388 (line in Coconut source)




_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def sendRequest(  #397 (line in Coconut source)
    x: T.Any,  #398 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_R_0]=Value  #399 (line in Coconut source)
    ) -> JSONRPC[Maybe[Either[AnyErrorObj, _coconut_typevar_R_0]]]:  #400 (line in Coconut source)
    """
    sendRequest :: (MonadLoggerIO m, ToJSON q, ToRequest q, FromResponse r) => q -> JSONRPCT m (Maybe (Either ErrorObj r))
    -- sends a request, and waits for its response. It results in Nothing if it
    --  doesn't get one, or one that isn't a tp (or for a notification, at once).
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(sendBatchRequest([x,], tp).__fmap__)(_coconut.operator.itemgetter((0)))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendRequest)  #397 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def sendBatchRequest(  #409 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any],  #410 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_R_1]=Value  #411 (line in Coconut source)
    ) -> JSONRPC[_coconut.typing.Sequence[Maybe[Either[AnyErrorObj, _coconut_typevar_R_1]]]]:  #412 (line in Coconut source)
    """
    sendBatchRequest :: (MonadLoggerIO m, ToJSON q, ToRequest q, FromResponse r) => [q] -> JSONRPCT m [Maybe (Either ErrorObj r)]
    -- several at once, which don't all need the same type of result: tp can be
    --  one that goes by the method
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(_in_session(_coconut_partial(_send, list(xs))).__bind__)(  #418 (line in Coconut source)
        lambda sent: _in_session(lambda _: _responses(tp, sent)))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendBatchRequest)  #409 (line in Coconut source)


if TYPE_CHECKING:  #423 (line in Coconut source)
    _Sent = _coconut.TypeAliasType("_Sent", '(_coconut.typing.Tuple[AnyRequest, _coconut.typing.Optional[TMVar[Maybe[AnyResponse]]]])')  # type: _coconut.typing.TypeAlias  #423 (line in Coconut source)
else:  #423 (line in Coconut source)
    _Sent = _coconut_type_alias('_Sent', '(_coconut.typing.Tuple[AnyRequest, _coconut.typing.Optional[TMVar[Maybe[AnyResponse]]]])', _coconut.globals())  #423 (line in Coconut source)



@do  #426 (line in Coconut source)
@_coconut_lazy_annotated  #427 (line in Coconut source)
async def _send(xs: T.List[T.Any], qs: Session) -> STM[T.List[_Sent]]:  #427 (line in Coconut source)
    is_dead = await readTVar(qs.dead)  #428 (line in Coconut source)
    sent: T.List[_Sent] = [await _to_send(qs, is_dead, x) for x in xs]  #429 (line in Coconut source)
    messages = [MsgRequest(req) for req, _ in sent]  #430 (line in Coconut source)
    if messages and not is_dead:  #431 (line in Coconut source)
        await writeTBMChan(  #432 (line in Coconut source)
            qs.outCh, messages[0] if len(messages) == 1 else MsgBatch(messages))  #433 (line in Coconut source)
    return pure(sent)  #435 (line in Coconut source)



@do  #438 (line in Coconut source)
@_coconut_lazy_annotated  #439 (line in Coconut source)
async def _to_send(qs: Session, is_dead: bool, x: T.Any) -> STM[_Sent]:  #439 (line in Coconut source)
    """A request, and where its response will be, unless it doesn't get one."""  #440 (line in Coconut source)
    last = T.cast(T.Any, await readTVar(qs.lastId)).getIdInt  #441 (line in Coconut source)
    if requestIsNotif(x) or is_dead:  #442 (line in Coconut source)
        return pure((buildRequest(qs.rpcVer, x, IdInt(last + 1)), None))  #443 (line in Coconut source)
    id_ = IdInt(last + 1)  #444 (line in Coconut source)
    response = await newEmptyTMVar  #445 (line in Coconut source)
    await writeTVar(qs.lastId, id_)  #446 (line in Coconut source)
    await modifyTVar(qs.sentReqs, lambda sent: frozendict({**sent, id_: response}))  #447 (line in Coconut source)
    return pure((buildRequest(qs.rpcVer, x, id_), response))  #448 (line in Coconut source)



@do  #451 (line in Coconut source)
@_coconut_lazy_annotated  #452 (line in Coconut source)
async def _responses(tp: T.Any, sent: T.List[_Sent]) -> STM[T.Any]:  #452 (line in Coconut source)
    return pure([  #453 (line in Coconut source)
        nothing if response is None  #454 (line in Coconut source)
        else (await takeTMVar(response)).__bind__(_coconut_partial(_result, tp, req.getReqMethod))  #455 (line in Coconut source)
        for req, response in sent])  #456 (line in Coconut source)



if TYPE_CHECKING:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def _result(tp: T.Any, name: str, res: AnyResponse) -> Maybe[Either[AnyErrorObj, T.Any]]:  #460 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Response, _coconut.typing.cast(Response, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #462 (line in Coconut source)
        if _coconut.is_instance(res, _coconut_case_instance_0):  #463 (line in Coconut source)
            _coconut_case_res_1 = res  #463 (line in Coconut source)
            return (fromResponse(tp, name, _coconut_case_res_1).__fmap__(Right))  #463 (line in Coconut source)
        return Just(Left(T.cast(T.Any, res).getError))  #465 (line in Coconut source)


#: receiveBatchRequest :: MonadLoggerIO m => JSONRPCT m (Maybe BatchRequest)
#: -- the next request, or several that came at once; Nothing once there are no
#: --  more, or if they're ignored
else:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    @_coconut_match_params('0 tp, name, res', {"tp": 'T.Any', "name": 'str', "res": 'AnyResponse', "return": 'Maybe[Either[AnyErrorObj, T.Any]]'})  #460 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #460 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #460 (line in Coconut source)
        if not _coconut_match_check_5:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #462 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #462 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #462 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_34  #462 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_35  #462 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, Response):  #462 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_36  #462 (line in Coconut source)
                    if not _coconut_match_kwargs:  #462 (line in Coconut source)
                        _coconut_match_check_5 = True  #462 (line in Coconut source)
            if _coconut_match_check_5:  #462 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #462 (line in Coconut source)
                name = _coconut_match_set_name_name  #462 (line in Coconut source)
                res = _coconut_match_set_name_res  #462 (line in Coconut source)

                return _coconut_tail_call_of(fromResponse(tp, name, res).__fmap__)(Right)  #463 (line in Coconut source)

        if not _coconut_match_check_5:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #465 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_37  #465 (line in Coconut source)
                if not _coconut_match_kwargs:  #465 (line in Coconut source)
                    _coconut_match_check_5 = True  #465 (line in Coconut source)
            if _coconut_match_check_5:  #465 (line in Coconut source)
                res = _coconut_match_set_name_res  #465 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Left(T.cast(T.Any, res).getError))  #465 (line in Coconut source)






        if _coconut_match_check_5 is False:  #460 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs)  #460 (line in Coconut source)




receiveBatchRequest: JSONRPC[Maybe[AnyBatchRequest]] = _in_session(  #471 (line in Coconut source)
    lambda qs: maybe(pure(nothing), readTBMChan, qs.reqCh))  #472 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #471 (line in Coconut source)


@do  #476 (line in Coconut source)
@_coconut_lazy_annotated  #477 (line in Coconut source)
async def _one_request() -> JSONRPC[Maybe[AnyRequest]]:  #477 (line in Coconut source)
    _coconut_case_match_to_2 = await receiveBatchRequest  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #479 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_sentinel  #479 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #479 (line in Coconut source)
    if not TYPE_CHECKING:  #479 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #479 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #479 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #479 (line in Coconut source)
            _coconut_match_set_name_req = _coconut.unmatched  #479 (line in Coconut source)
            req = _coconut.unmatched  #479 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #479 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #479 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #479 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_temp_38[0]  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, SingleRequest if TYPE_CHECKING or _coconut_type(SingleRequest) is _coconut_type else _coconut_checkable(SingleRequest)):  #479 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, SingleRequest, 'SingleRequest', 1)  # type: _coconut_matched_fields  #479 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #479 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_40[0]  #479 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #479 (line in Coconut source)
        if _coconut_case_match_check_2:  #479 (line in Coconut source)
            req = _coconut_match_set_name_req  #479 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #479 (line in Coconut source)
        return pure(Just(req))  #480 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #481 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #481 (line in Coconut source)
            if TYPE_CHECKING:  #481 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #481 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #481 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_38 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #481 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #481 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #481 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #481 (line in Coconut source)
            session: Session = await ask  #482 (line in Coconut source)
            ver = session.rpcVer  #483 (line in Coconut source)
            await sendResponse(  #484 (line in Coconut source)
                OrphanError(ver, errorInvalid(String("not accepting batches"))))  #485 (line in Coconut source)
            return pure(nothing)  #487 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #488 (line in Coconut source)
        if TYPE_CHECKING:  #488 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #488 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #488 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #488 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #488 (line in Coconut source)
                _coconut_case_match_check_2 = True  #488 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #488 (line in Coconut source)
            return pure(nothing)  #489 (line in Coconut source)


    #: receiveRequest :: MonadLoggerIO m => JSONRPCT m (Maybe Request)
    #: -- the next request; a batch of them gets an error, and results in Nothing
    if _coconut_case_match_check_2 is False:  #478 (line in Coconut source)
        if TYPE_CHECKING:  #478 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #478 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #478 (line in Coconut source)
                _coconut.match_already_handled()  #478 (line in Coconut source)
            else:  #478 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #478 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #478 (line in Coconut source)


receiveRequest: JSONRPC[Maybe[AnyRequest]] = asks(ident).__bind__(  #494 (line in Coconut source)
    lambda _: _one_request())  #495 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #494 (line in Coconut source)
    _coconut.globals())  #495 (line in Coconut source)


@do  #499 (line in Coconut source)
@_coconut_lazy_annotated  #500 (line in Coconut source)
async def serveRequests(tp: T.Any, respond: _coconut.typing.Callable[[T.Any], JSONRPC[T.Any]]) -> JSONRPC[Unit]:  #500 (line in Coconut source)
    """
    serveRequests :: (FromRequest q, ToJSON r) => Respond q (JSONRPCT m) r -> JSONRPCT m ()
    -- answers requests, one after another, until there are no more (which every
    --  one of Haskell's examples has to write): see buildResponse
    """  #505 (line in Coconut source)
    _coconut_case_match_to_3 = await receiveBatchRequest  #506 (line in Coconut source)
    if not TYPE_CHECKING:  #507 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_sentinel  #507 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #507 (line in Coconut source)
    if TYPE_CHECKING:  #507 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #507 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #507 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #507 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #507 (line in Coconut source)
            _coconut_case_match_check_3 = True  #507 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #507 (line in Coconut source)
        return pure(())  #508 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #509 (line in Coconut source)
        if not TYPE_CHECKING:  #509 (line in Coconut source)
            _coconut_case_fact_2 = _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #509 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #509 (line in Coconut source)
            if TYPE_CHECKING:  #509 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #509 (line in Coconut source)
                _coconut_match_set_name_req = _coconut.unmatched  #509 (line in Coconut source)
                req = _coconut.unmatched  #509 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #509 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #509 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43[0]  #509 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, SingleRequest if TYPE_CHECKING or _coconut_type(SingleRequest) is _coconut_type else _coconut_checkable(SingleRequest)):  #509 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, SingleRequest, 'SingleRequest', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #509 (line in Coconut source)
                            _coconut_match_set_name_req = _coconut_match_temp_46[0]  #509 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #509 (line in Coconut source)
            if _coconut_case_match_check_3:  #509 (line in Coconut source)
                req = _coconut_match_set_name_req  #509 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #509 (line in Coconut source)
            await mapM_(sendResponse, catMaybes([await buildResponse(tp, respond, req),]))  #510 (line in Coconut source)
        else:  #511 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #511 (line in Coconut source)
                if TYPE_CHECKING:  #511 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #511 (line in Coconut source)
                    _coconut_match_set_name_reqs = _coconut.unmatched  #511 (line in Coconut source)
                    reqs = _coconut.unmatched  #511 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #511 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_43 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #511 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #511 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47[0]  #511 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_48, BatchRequest if TYPE_CHECKING or _coconut_type(BatchRequest) is _coconut_type else _coconut_checkable(BatchRequest)):  #511 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, BatchRequest, 'BatchRequest', 1)  # type: _coconut_matched_fields  #511 (line in Coconut source)
                            if _coconut_match_temp_49 is not None:  #511 (line in Coconut source)
                                _coconut_match_set_name_reqs = _coconut_match_temp_49[0]  #511 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #511 (line in Coconut source)
                if _coconut_case_match_check_3:  #511 (line in Coconut source)
                    reqs = _coconut_match_set_name_reqs  #511 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #511 (line in Coconut source)
                answers: T.List[AnyResponse] = list(  #512 (line in Coconut source)
                    catMaybes([await buildResponse(tp, respond, req) for req in reqs]))  #513 (line in Coconut source)
                if answers:  #515 (line in Coconut source)
                    await sendBatchResponse(BatchResponse(answers))  #516 (line in Coconut source)
            else:  #506 (line in Coconut source)
                if TYPE_CHECKING:  #506 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #506 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #506 (line in Coconut source)
                        _coconut.match_already_handled()  #506 (line in Coconut source)
                    elif _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #506 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #506 (line in Coconut source)
                        _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_3))[0]  #506 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(SingleRequest, 1)[0] or SingleRequest) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(BatchRequest, 1)[0] or BatchRequest):  #506 (line in Coconut source)
                            _coconut.match_already_handled()  #506 (line in Coconut source)
                        else:  #506 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #506 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #506 (line in Coconut source)
                    else:  #506 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #506 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #506 (line in Coconut source)

    return serveRequests(tp, respond)  #517 (line in Coconut source)


# Running it:



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #534 (line in Coconut source)
def runJSONRPCT(  #523 (line in Coconut source)
    ver: Ver,  #524 (line in Coconut source)
    ignore: bool,  #525 (line in Coconut source)
    sink: ConduitT[bytes, T.Any, T.Any],  #526 (line in Coconut source)
    source: ConduitT[T.Any, bytes, T.Any],  #527 (line in Coconut source)
    action: JSONRPC[_coconut_typevar_A_2]  #528 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #529 (line in Coconut source)
    """
    runJSONRPCT :: (MonadLoggerIO m, MonadUnliftIO m) => Ver -> Bool -> ConduitT ByteString Void m () -> ConduitT () ByteString m () -> JSONRPCT m a -> m a
    -- a session over what sends bytes, and gives those that are received;
    --  ignore says whether to ignore requests from the other end
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(atomically(initSession(ver, ignore)).__bind__)(  #535 (line in Coconut source)
        lambda qs: withAsync(  #536 (line in Coconut source)
            _receive(qs, source),  #537 (line in Coconut source)
            lambda _: withAsync(_send_out(qs, sink), lambda sender: withAsync(  #538 (line in Coconut source)
                runReaderT(processIncoming(), qs),  #539 (line in Coconut source)
                lambda _: runReaderT(action, qs).__bind__(  #540 (line in Coconut source)
                    lambda result:  #541 (line in Coconut source)
                    (seqM)(  #543 (line in Coconut source)
                    (seqM)(  #542 (line in Coconut source)
                    atomically(closeTBMChan(qs.outCh)),  #541 (line in Coconut source)
                    wait(sender)),  #542 (line in Coconut source)
                    pure(result)))))))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runJSONRPCT)  #523 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def _receive(qs: Session, source: ConduitT[T.Any, bytes, T.Any]) -> IO[Unit]:  #550 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(runConduit(fuse(  #551 (line in Coconut source)
        fuse(source, decodeConduit(qs.rpcVer)),  #552 (line in Coconut source)
        _C.mapM_(lambda x: atomically(writeTBMChan(qs.inCh, x))))),  #553 (line in Coconut source)
        atomically(closeTBMChan(qs.inCh)))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive)  #550 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def _send_out(qs: Session, sink: ConduitT[bytes, T.Any, T.Any]) -> IO[Unit]:  #557 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(runConduit(fuse(  #558 (line in Coconut source)
        fuse(  #559 (line in Coconut source)
            _C.repeatWhileM(atomically(readTBMChan(qs.outCh)), isJust), _C.map(fromJust)),  #560 (line in Coconut source)
        fuse(encodeConduit(), sink)  #562 (line in Coconut source)
        )).__fmap__(const(())), atomically(closeTBMChan(qs.outCh)))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_out)  #557 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def _over(ver: Ver, ignore: bool, action: JSONRPC[T.Any], sock: Socket) -> IO[T.Any]:  #566 (line in Coconut source)
    return _coconut_tail_call_of(runJSONRPCT)(  #567 (line in Coconut source)
        ver,  #568 (line in Coconut source)
        ignore,  #569 (line in Coconut source)
        _C.mapM_(lambda message: sendAll(sock, message + b"\n")),  #570 (line in Coconut source)
        _C.repeatWhileM(recv(sock, 4096), bool),  #571 (line in Coconut source)
        action)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #566 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #576 (line in Coconut source)

@_coconut_tco  #585 (line in Coconut source)
def jsonrpcTCPClient(  #576 (line in Coconut source)
    ver: Ver,  #577 (line in Coconut source)
    ignore: bool,  #578 (line in Coconut source)
    host: str,  #579 (line in Coconut source)
    port: _coconut.typing.Union[int, str],  #580 (line in Coconut source)
    action: JSONRPC[_coconut_typevar_A_3]  #581 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #582 (line in Coconut source)
    """
    jsonrpcTCPClient :: (MonadLoggerIO m, MonadUnliftIO m) => Ver -> Bool -> ClientSettings -> JSONRPCT m a -> m a
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(runTCPClient)(host, str(port), _coconut_partial(_over, ver, ignore, action))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonrpcTCPClient)  #576 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def jsonrpcTCPServer(  #589 (line in Coconut source)
    ver: Ver,  #590 (line in Coconut source)
    ignore: bool,  #591 (line in Coconut source)
    host: Maybe[str],  #592 (line in Coconut source)
    port: _coconut.typing.Union[int, str],  #593 (line in Coconut source)
    action: JSONRPC[T.Any]  #594 (line in Coconut source)
    ) -> IO[Unit]:  #595 (line in Coconut source)
    """
    jsonrpcTCPServer :: (MonadLoggerIO m, MonadUnliftIO m) => Ver -> Bool -> ServerSettings -> JSONRPCT m () -> m a
    -- does action with each client, in a thread of its own
    """  #599 (line in Coconut source)
    return _coconut_tail_call_of(runTCPServer)(host, str(port), _coconut_partial(_over, ver, ignore, action))  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonrpcTCPServer)  #589 (line in Coconut source)


__all__ = [  #603 (line in Coconut source)
    "decodeConduit",  #604 (line in Coconut source)
    "encodeConduit",  #605 (line in Coconut source)
    "initSession",  #606 (line in Coconut source)
    "JSONRPC",  #607 (line in Coconut source)
    "jsonrpcTCPClient",  #608 (line in Coconut source)
    "jsonrpcTCPServer",  #609 (line in Coconut source)
    "processIncoming",  #610 (line in Coconut source)
    "receiveBatchRequest",  #611 (line in Coconut source)
    "receiveRequest",  #612 (line in Coconut source)
    "runJSONRPCT",  #613 (line in Coconut source)
    "sendBatchRequest",  #614 (line in Coconut source)
    "sendBatchResponse",  #615 (line in Coconut source)
    "sendMessage",  #616 (line in Coconut source)
    "sendRequest",  #617 (line in Coconut source)
    "sendResponse",  #618 (line in Coconut source)
    "SentRequests",  #619 (line in Coconut source)
    "serveRequests",  #620 (line in Coconut source)
    "Session"]  #621 (line in Coconut source)
