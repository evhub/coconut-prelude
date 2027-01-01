#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21c63cb0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Acid/Remote.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acid.Remote: a state that's used by programs other than the one that has
it open, over a socket.

In the program that has it:

    forkIO(acidServer(sharedSecretCheck(frozenset({b"s3cret"})), 8080, acid))

And in the others, which know the same events (decorated with acidEvent, for
their names and types; what they do is only done by the server):

    remote = await openRemoteState(sharedSecretPerform(b"s3cret"), "localhost", 8080, KeyValue(fd{}))
    await update(remote, insertKey("a", "1"))

What's sent isn't encrypted, not even the secret, and whoever may use the
state can do anything with it, so this is for programs on one computer, or in
a network that's trusted. acidServerSockAddr can use a Unix socket.

It's the protocol of Haskell's acid-state.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import errno as _errno  #22 (line in Coconut source)
import hmac as _hmac  #23 (line in Coconut source)
import os as _os  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.base.do_notation import do  #27 (line in Coconut source)
from prelude.base.foldable import mapM_  #28 (line in Coconut source)
from prelude.base.io import IO  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import Unit  #30 (line in Coconut source)
from prelude.base.types import either  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #31 (line in Coconut source)
from prelude.Control.Concurrent import forkFinally  #31 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #31 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #31 (line in Coconut source)
from prelude.Control.Concurrent.Async import race_  #32 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #32 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #33 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #33 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #33 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #33 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #34 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #34 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #34 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #34 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import flushTQueue  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #38 (line in Coconut source)
from prelude.Control.Exception import bracket  #41 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #41 (line in Coconut source)
from prelude.Control.Exception import catch  #41 (line in Coconut source)
from prelude.Control.Exception import finally_  #41 (line in Coconut source)
from prelude.Control.Exception import onException  #41 (line in Coconut source)
from prelude.Control.Exception import throwIO  #41 (line in Coconut source)
from prelude.Control.Exception import try_  #41 (line in Coconut source)
from prelude.Control.Monad import forever  #44 (line in Coconut source)
from prelude.Data.Acid.Abstract import AcidState  #45 (line in Coconut source)
from prelude.Data.Acid.Abstract import Outcome  #45 (line in Coconut source)
from prelude.Data.Acid.Abstract import createArchive  #45 (line in Coconut source)
from prelude.Data.Acid.Abstract import createCheckpoint  #45 (line in Coconut source)
from prelude.Data.Acid.Abstract import queryCold  #45 (line in Coconut source)
from prelude.Data.Acid.Common import Event  #48 (line in Coconut source)
from prelude.Data.Acid.Common import MethodMap  #48 (line in Coconut source)
from prelude.Data.Acid.Common import Query  #48 (line in Coconut source)
from prelude.Data.Acid.Common import Tagged  #48 (line in Coconut source)
from prelude.Data.Acid.Common import Update  #48 (line in Coconut source)
from prelude.Data.Acid.Common import _event_of  #48 (line in Coconut source)
from prelude.Data.Acid.Common import _lookup  #48 (line in Coconut source)
from prelude.Data.Acid.Common import _right  #48 (line in Coconut source)
from prelude.Data.Acid.Common import acidEvents  #48 (line in Coconut source)
from prelude.Data.Serialize.Get import Done  #51 (line in Coconut source)
from prelude.Data.Serialize.Get import Fail  #51 (line in Coconut source)
from prelude.Data.Serialize.Get import Get  #51 (line in Coconut source)
from prelude.Data.Serialize.Get import Partial  #51 (line in Coconut source)
from prelude.Data.Serialize.Get import Result  #51 (line in Coconut source)
from prelude.Data.Serialize.Get import getWord8  #51 (line in Coconut source)
from prelude.Data.Serialize.Get import runGetPartial  #51 (line in Coconut source)
from prelude.Data.Serialize.Put import Put  #60 (line in Coconut source)
from prelude.Data.Serialize.Put import putWord8  #60 (line in Coconut source)
from prelude.Data.Serialize.Put import runPut  #60 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #61 (line in Coconut source)
from prelude.Network.Socket import AF_INET6  #61 (line in Coconut source)
from prelude.Network.Socket import AF_UNIX  #61 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #61 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #61 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #61 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #61 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet6  #61 (line in Coconut source)
from prelude.Network.Socket import SockAddrUnix  #61 (line in Coconut source)
from prelude.Network.Socket import Socket  #61 (line in Coconut source)
from prelude.Network.Socket import Stream  #61 (line in Coconut source)
from prelude.Network.Socket import accept  #61 (line in Coconut source)
from prelude.Network.Socket import bind  #61 (line in Coconut source)
from prelude.Network.Socket import close  #61 (line in Coconut source)
from prelude.Network.Socket import connect  #61 (line in Coconut source)
from prelude.Network.Socket import defaultProtocol  #61 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #61 (line in Coconut source)
from prelude.Network.Socket import listen  #61 (line in Coconut source)
from prelude.Network.Socket import maxListenQueue  #61 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #61 (line in Coconut source)
from prelude.Network.Socket import socket  #61 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #84 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #84 (line in Coconut source)
import prelude.Data.Serialize as _S  #85 (line in Coconut source)


class CommChannel(_coconut.NamedTuple("CommChannel", [("ccPut", '_coconut.typing.Callable[[bytes], IO[Unit]]'), ("ccGetSome", '_coconut.typing.Callable[[int], IO[bytes]]'), ("ccClose", 'IO[Unit]')])):  #88 (line in Coconut source)
    """
    data CommChannel = CommChannel
        { ccPut :: ByteString -> IO ()
        , ccGetSome :: Int -> IO ByteString  -- b"" at the end
        , ccClose :: IO ()
        }
    -- anything that bytes can be sent over, both ways
    """  #100 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('ccPut', 'ccGetSome', 'ccClose')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        ccPut: _coconut.typing.Callable[[bytes], IO[Unit]]  #88 (line in Coconut source)
        ccGetSome: _coconut.typing.Callable[[int], IO[bytes]]  #88 (line in Coconut source)
        ccClose: IO[Unit]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ccPut, ccGetSome, ccClose,) = _coconut.data_field_getters(3)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ccPut', 'ccGetSome', 'ccClose'))  #88 (line in Coconut source)

class AcidRemoteException(Exception):  #103 (line in Coconut source)
    """
    data AcidRemoteException
        = RemoteConnectionError
        | AcidStateClosed
        | SerializeError String
        | AuthenticationError String
    """  #110 (line in Coconut source)


class RemoteConnectionError(AcidRemoteException):  #113 (line in Coconut source)
    """
    The connection was lost before there was an answer, so an update may have
    been done, or not; or the event failed there.
    """  #117 (line in Coconut source)


class AcidStateClosed(AcidRemoteException):  #120 (line in Coconut source)
    """It was closed on this side."""  #121 (line in Coconut source)


class SerializeError(AcidRemoteException):  #124 (line in Coconut source)
    """What was received isn't in the right format."""  #125 (line in Coconut source)


class AuthenticationError(AcidRemoteException):  #128 (line in Coconut source)
    """The server didn't accept the secret."""  #129 (line in Coconut source)


def _channel(s: Socket) -> CommChannel:  #132 (line in Coconut source)
    return CommChannel(_coconut_partial(sendAll, s), _coconut_partial(recv, s), close(s))  #132 (line in Coconut source)


# Who may use the state:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel)  #132 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def skipAuthenticationCheck(_: CommChannel) -> IO[bool]:  #138 (line in Coconut source)
    """
    skipAuthenticationCheck :: CommChannel -> IO Bool
    -- anyone, for servers
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(True)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipAuthenticationCheck)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def skipAuthenticationPerform(_: CommChannel) -> IO[Unit]:  #146 (line in Coconut source)
    """
    skipAuthenticationPerform :: CommChannel -> IO ()
    -- the same for clients
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipAuthenticationPerform)  #146 (line in Coconut source)


def sharedSecretCheck(secrets: T.AbstractSet[bytes]) -> _coconut.typing.Callable[[CommChannel], IO[bool]]:  #154 (line in Coconut source)
    """
    sharedSecretCheck :: Set ByteString -> CommChannel -> IO Bool
    -- anyone who has one of some secrets, for servers
    """  #158 (line in Coconut source)
    return lambda channel: channel.ccGetSome(1024).__bind__(  #159 (line in Coconut source)
        lambda given: channel.ccPut(b"OK" if _matches(given, secrets) else b"FAIL").__fmap__(  #160 (line in Coconut source)
            lambda _: _matches(given, secrets)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sharedSecretCheck)  #154 (line in Coconut source)


def _matches(given: bytes, secrets: T.AbstractSet[bytes]) -> bool:  #166 (line in Coconut source)
    """Whether it's one of the secrets, in a time that doesn't tell how much of it is right."""  #167 (line in Coconut source)
    return any([_hmac.compare_digest(given, secret) for secret in secrets])  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #166 (line in Coconut source)


def sharedSecretPerform(secret: bytes) -> _coconut.typing.Callable[[CommChannel], IO[Unit]]:  #171 (line in Coconut source)
    """
    sharedSecretPerform :: ByteString -> CommChannel -> IO ()
    -- the same for clients
    """  #175 (line in Coconut source)
    return lambda channel: channel.ccPut(secret).__bind__(lambda _: channel.ccGetSome(1024)).__bind__(  #176 (line in Coconut source)
        lambda answer: IO.__pure__(()) if answer == b"OK" else throwIO(  #177 (line in Coconut source)
            AuthenticationError("shared secret authentication failed.")))  #178 (line in Coconut source)


# What's sent:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sharedSecretPerform)  #171 (line in Coconut source)


class _coconut_union_Command(_coconut.union_base):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    if TYPE_CHECKING:  #186 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RunQuery], _coconut.typing.Type[RunUpdate], _coconut.typing.Type[CreateCheckpoint], _coconut.typing.Type[CreateArchive]], ...]]'  #186 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Command]]'  #186 (line in Coconut source)
    else:  #186 (line in Coconut source)
        _coconut_union_variants = ('RunQuery', 'RunUpdate', 'CreateCheckpoint', 'CreateArchive')  #186 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Command = _coconut.class_named(_coconut_py_str('Command'))(_coconut_union_Command)  #186 (line in Coconut source)
class RunQuery(_coconut_union_Command, _coconut.NamedTuple("RunQuery", [("tagged", 'Tagged')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('tagged',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        tagged: Tagged  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagged,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagged',))  #187 (line in Coconut source)
class RunUpdate(_coconut_union_Command, _coconut.NamedTuple("RunUpdate", [("tagged", 'Tagged')]), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('tagged',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        tagged: Tagged  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagged,) = _coconut.data_field_getters(1)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagged',))  #188 (line in Coconut source)
class CreateCheckpoint(_coconut_union_Command, _coconut.collections.namedtuple("CreateCheckpoint", ()), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ()  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)

class CreateArchive(_coconut_union_Command, _coconut.collections.namedtuple("CreateArchive", ()), _coconut.union_variant):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ()  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)



if TYPE_CHECKING:  #186 (line in Coconut source)
    Command: _coconut.typing.TypeAlias = RunQuery | RunUpdate | CreateCheckpoint | CreateArchive  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    _coconut_union_Command.__union_variants__ = (RunQuery, RunUpdate, CreateCheckpoint, CreateArchive)  #186 (line in Coconut source)
    _coconut_union_Command.__union__ = _coconut_union_Command  #186 (line in Coconut source)
    Command = _coconut_union_Command  #186 (line in Coconut source)

class _coconut_union_Response(_coconut.union_base):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ResultOf], _coconut.typing.Type[Acknowledgement], _coconut.typing.Type[ConnectionFailed]], ...]]'  #193 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Response]]'  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        _coconut_union_variants = ('ResultOf', 'Acknowledgement', 'ConnectionFailed')  #193 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Response = _coconut.class_named(_coconut_py_str('Response'))(_coconut_union_Response)  #193 (line in Coconut source)
class ResultOf(_coconut_union_Response, _coconut.NamedTuple("ResultOf", [("result", 'bytes')]), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('result',)  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        result: bytes  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #194 (line in Coconut source)
class Acknowledgement(_coconut_union_Response, _coconut.collections.namedtuple("Acknowledgement", ()), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ()  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

class ConnectionFailed(_coconut_union_Response, _coconut.collections.namedtuple("ConnectionFailed", ()), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ()  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)



if TYPE_CHECKING:  #193 (line in Coconut source)
    Response: _coconut.typing.TypeAlias = ResultOf | Acknowledgement | ConnectionFailed  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    _coconut_union_Response.__union_variants__ = (ResultOf, Acknowledgement, ConnectionFailed)  #193 (line in Coconut source)
    _coconut_union_Response.__union__ = _coconut_union_Response  #193 (line in Coconut source)
    Response = _coconut_union_Response  #193 (line in Coconut source)

@_coconut_tco  #199 (line in Coconut source)
def _put_tagged(tagged: Tagged) -> Put:  #199 (line in Coconut source)
    return _coconut_tail_call_of(_S.put(tagged[0].encode("utf-8")).__mappend__)(_S.put(tagged[1]))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_tagged)  #199 (line in Coconut source)


_get_tagged: Get[Tagged] = _S.get(bytes).__bind__(  #203 (line in Coconut source)
    lambda tag: _S.get(bytes).__fmap__(lambda bs: (tag.decode("utf-8"), bs)))  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _put_command(command: Command) -> Put:  #208 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #208 (line in Coconut source)
            if _coconut.isinstance(command, RunQuery) or _coconut.isinstance(command, RunUpdate) or _coconut.isinstance(command, CreateCheckpoint) or _coconut.isinstance(command, CreateArchive):  #208 (line in Coconut source)
                pass  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                _coconut.match_must_be_total(command)  #208 (line in Coconut source)
        if _coconut.isinstance(command, RunQuery):  #210 (line in Coconut source)
            _coconut_case_tagged_0 = command.tagged  #210 (line in Coconut source)
            return putWord8(0).__mappend__(_put_tagged(_coconut_case_tagged_0))  #210 (line in Coconut source)
        if _coconut.isinstance(command, RunUpdate):  #211 (line in Coconut source)
            _coconut_case_tagged_1 = command.tagged  #211 (line in Coconut source)
            return putWord8(1).__mappend__(_put_tagged(_coconut_case_tagged_1))  #211 (line in Coconut source)
        if _coconut.isinstance(command, CreateCheckpoint):  #212 (line in Coconut source)
            return putWord8(2)  #212 (line in Coconut source)
        if _coconut.isinstance(command, CreateArchive):  #213 (line in Coconut source)
            return putWord8(3)  #213 (line in Coconut source)


        raise _coconut.NotImplementedError  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('1 command', {"command": 'Command', "return": 'Put'})  #208 (line in Coconut source)
    def _put_command(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        if not _coconut_match_check_0:  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, RunQuery):  #210 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is RunQuery and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, RunQuery, 'RunQuery', 1)  #210 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_tagged = _coconut_match_temp_1[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                tagged = _coconut_match_set_name_tagged  #210 (line in Coconut source)

                return _coconut_tail_call_of(putWord8(0).__mappend__)(_put_tagged(tagged))  #210 (line in Coconut source)

        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, RunUpdate):  #211 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is RunUpdate and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, RunUpdate, 'RunUpdate', 1)  #211 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_tagged = _coconut_match_temp_3[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                tagged = _coconut_match_set_name_tagged  #211 (line in Coconut source)

                return _coconut_tail_call_of(putWord8(1).__mappend__)(_put_tagged(tagged))  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, CreateCheckpoint):  #212 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is CreateCheckpoint and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, CreateCheckpoint, 'CreateCheckpoint', 0)  #212 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)

                return _coconut_tail_call_of(putWord8)(2)  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CreateArchive):  #213 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is CreateArchive and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, CreateArchive, 'CreateArchive', 0)  #213 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)

                return _coconut_tail_call_of(putWord8)(3)  #213 (line in Coconut source)



        if _coconut_match_check_0 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_command', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _command_after(tag: int) -> Get[Command]:  #216 (line in Coconut source)

        if tag == 0:  #218 (line in Coconut source)
            return _get_tagged.__fmap__(RunQuery)  #218 (line in Coconut source)
        if tag == 1:  #219 (line in Coconut source)
            return _get_tagged.__fmap__(RunUpdate)  #219 (line in Coconut source)
        if tag == 2:  #220 (line in Coconut source)
            return Get.__pure__(CreateCheckpoint())  #220 (line in Coconut source)
        if tag == 3:  #221 (line in Coconut source)
            return Get.__pure__(CreateArchive())  #221 (line in Coconut source)
        return Get.__fail__(f"no command has the tag {tag}")  #222 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('0 tag', {"tag": 'int', "return": 'Get[Command]'})  #216 (line in Coconut source)
    def _command_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        if not _coconut_match_check_1:  #218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)

                return _coconut_tail_call_of(_get_tagged.__fmap__)(RunQuery)  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            if _coconut_match_args_len == 1:  #219 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)

                return _coconut_tail_call_of(_get_tagged.__fmap__)(RunUpdate)  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(CreateCheckpoint())  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                if _coconut_match_args[0] == 3:  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(CreateArchive())  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #222 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_8  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #222 (line in Coconut source)

                return _coconut_tail_call_of(Get.__fail__)(f"no command has the tag {tag}")  #222 (line in Coconut source)



        if _coconut_match_check_1 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _command_after', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _put_response(response: Response) -> Put:  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(response, ResultOf) or _coconut.isinstance(response, Acknowledgement) or _coconut.isinstance(response, ConnectionFailed):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(response)  #225 (line in Coconut source)
        if _coconut.isinstance(response, ResultOf):  #227 (line in Coconut source)
            bs = response.result  #227 (line in Coconut source)
            return putWord8(0).__mappend__(_S.put(bs))  #227 (line in Coconut source)
        if _coconut.isinstance(response, Acknowledgement):  #228 (line in Coconut source)
            return putWord8(1)  #228 (line in Coconut source)
        if _coconut.isinstance(response, ConnectionFailed):  #229 (line in Coconut source)
            return putWord8(2)  #229 (line in Coconut source)


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('1 response', {"response": 'Response', "return": 'Put'})  #225 (line in Coconut source)
    def _put_response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_2:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ResultOf):  #227 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is ResultOf and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, ResultOf, 'ResultOf', 1)  #227 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_10[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_2 = True  #227 (line in Coconut source)
            if _coconut_match_check_2:  #227 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #227 (line in Coconut source)

                return _coconut_tail_call_of(putWord8(0).__mappend__)(_S.put(bs))  #227 (line in Coconut source)

        if not _coconut_match_check_2:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Acknowledgement):  #228 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Acknowledgement and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Acknowledgement, 'Acknowledgement', 0)  #228 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_2 = True  #228 (line in Coconut source)
            if _coconut_match_check_2:  #228 (line in Coconut source)

                return _coconut_tail_call_of(putWord8)(1)  #228 (line in Coconut source)

        if not _coconut_match_check_2:  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ConnectionFailed):  #229 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is ConnectionFailed and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, ConnectionFailed, 'ConnectionFailed', 0)  #229 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_2 = True  #229 (line in Coconut source)
            if _coconut_match_check_2:  #229 (line in Coconut source)

                return _coconut_tail_call_of(putWord8)(2)  #229 (line in Coconut source)



        if _coconut_match_check_2 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_response', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _response_after(tag: int) -> Get[Response]:  #232 (line in Coconut source)

        if tag == 0:  #234 (line in Coconut source)
            return _S.get(bytes).__fmap__(ResultOf)  #234 (line in Coconut source)
        if tag == 1:  #235 (line in Coconut source)
            return Get.__pure__(Acknowledgement())  #235 (line in Coconut source)
        if tag == 2:  #236 (line in Coconut source)
            return Get.__pure__(ConnectionFailed())  #236 (line in Coconut source)
        return Get.__fail__(f"no response has the tag {tag}")  #237 (line in Coconut source)


else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('0 tag', {"tag": 'int', "return": 'Get[Response]'})  #232 (line in Coconut source)
    def _response_after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        if not _coconut_match_check_3:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_3 = True  #234 (line in Coconut source)
            if _coconut_match_check_3:  #234 (line in Coconut source)

                return _coconut_tail_call_of(_S.get(bytes).__fmap__)(ResultOf)  #234 (line in Coconut source)

        if not _coconut_match_check_3:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_3 = True  #235 (line in Coconut source)
            if _coconut_match_check_3:  #235 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(Acknowledgement())  #235 (line in Coconut source)

        if not _coconut_match_check_3:  #236 (line in Coconut source)
            if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_3 = True  #236 (line in Coconut source)
            if _coconut_match_check_3:  #236 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(ConnectionFailed())  #236 (line in Coconut source)

        if not _coconut_match_check_3:  #237 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #237 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_15  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_3 = True  #237 (line in Coconut source)
            if _coconut_match_check_3:  #237 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #237 (line in Coconut source)

                return _coconut_tail_call_of(Get.__fail__)(f"no response has the tag {tag}")  #237 (line in Coconut source)



        if _coconut_match_check_3 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response_after', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)




_get_command: Get[Command] = getWord8.__bind__(_command_after)  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)
_get_response: Get[Response] = getWord8.__bind__(_response_after)  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _receive_all(  #244 (line in Coconut source)
    channel: CommChannel,  #245 (line in Coconut source)
    decoder: Get[T.Any],  #246 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #247 (line in Coconut source)
    ) -> IO[Unit]:  #248 (line in Coconut source)
    """Decodes values, one after another, until the other side has nothing more to send."""  #249 (line in Coconut source)
    return _coconut_tail_call_of(_receiving)(channel, decoder, use, runGetPartial(decoder, b""))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive_all)  #244 (line in Coconut source)


@do  #253 (line in Coconut source)
@_coconut_lazy_annotated  #254 (line in Coconut source)
async def _receiving(  #254 (line in Coconut source)
    channel: CommChannel,  #255 (line in Coconut source)
    decoder: Get[T.Any],  #256 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #257 (line in Coconut source)
    so_far: Result[T.Any]  #258 (line in Coconut source)
    ) -> IO[Unit]:  #259 (line in Coconut source)
    _coconut_case_match_to_0 = so_far  #260 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #261 (line in Coconut source)
    if TYPE_CHECKING:  #261 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #261 (line in Coconut source)
        _coconut_match_set_name_msg = _coconut.unmatched  #261 (line in Coconut source)
        msg = _coconut.unmatched  #261 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #261 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Fail, 'Fail', 2)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #261 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_match_temp_16[0]  #261 (line in Coconut source)
            _coconut_case_match_check_0 = True  #261 (line in Coconut source)
    if _coconut_case_match_check_0:  #261 (line in Coconut source)
        msg = _coconut_match_set_name_msg  #261 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #261 (line in Coconut source)
        return throwIO(SerializeError(msg))  #262 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #263 (line in Coconut source)
        if TYPE_CHECKING:  #263 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #263 (line in Coconut source)
            _coconut_match_set_name_resume = _coconut.unmatched  #263 (line in Coconut source)
            resume = _coconut.unmatched  #263 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #263 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #263 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_match_temp_17[0]  #263 (line in Coconut source)
                _coconut_case_match_check_0 = True  #263 (line in Coconut source)
        if _coconut_case_match_check_0:  #263 (line in Coconut source)
            resume = _coconut_match_set_name_resume  #263 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #263 (line in Coconut source)
            bs = await channel.ccGetSome(4096)  #264 (line in Coconut source)
            return (  #265 (line in Coconut source)
                _receiving(channel, decoder, use, resume(bs)) if bs else IO.__pure__(()))  #266 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #268 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #268 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #268 (line in Coconut source)
            x = _coconut.unmatched  #268 (line in Coconut source)
            rest = _coconut.unmatched  #268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #268 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 2)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #268 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18[0]  #268 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #268 (line in Coconut source)
                _coconut_case_match_check_0 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_0:  #268 (line in Coconut source)
            x = _coconut_match_set_name_x  #268 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #268 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #268 (line in Coconut source)
            await use(x)  #269 (line in Coconut source)
            return _receiving(channel, decoder, use, runGetPartial(decoder, rest))  #270 (line in Coconut source)


    # Servers:


    if _coconut_case_match_check_0 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #260 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Fail, 2)[0] or Fail) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Partial, 1)[0] or Partial) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 2)[0] or Done):  #260 (line in Coconut source)
                _coconut.match_already_handled()  #260 (line in Coconut source)
            else:  #260 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #260 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #260 (line in Coconut source)
            assert not _coconut.isinstance(so_far, (_coconut.unhandled_data_type(Fail, 2)[0] or Fail, _coconut.unhandled_data_type(Partial, 1)[0] or Partial, _coconut.unhandled_data_type(Done, 2)[0] or Done))  #260 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def process(channel: CommChannel, acid: AcidState[T.Any]) -> IO[Unit]:  #276 (line in Coconut source)
    """
    process :: CommChannel -> AcidState st -> IO ()
    -- does what the other side of a channel asks for, until it's closed
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(newChan.__bind__)(lambda answers: withAsync(  #281 (line in Coconut source)
        _answering(channel, answers),  #282 (line in Coconut source)
        lambda _: _receive_all(channel, _get_command, _coconut_partial(_do_command, acid, answers))))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(process)  #276 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _answering(channel: CommChannel, answers: Chan[IO[Response]]) -> IO[T.Any]:  #287 (line in Coconut source)
    """Sends answers in the order of what was asked, once there are any."""  #288 (line in Coconut source)
    return _coconut_tail_call_of(forever)(readChan(answers).__bind__(ident).__bind__(  #289 (line in Coconut source)
        lambda response: channel.ccPut(runPut(_put_response(response)))))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answering)  #287 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def _do_command(acid: AcidState[T.Any], answers: Chan[IO[Response]], command: Command) -> IO[Unit]:  #294 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #294 (line in Coconut source)
            if _coconut.isinstance(command, RunUpdate) or _coconut.isinstance(command, RunQuery) or _coconut.isinstance(command, CreateCheckpoint) or _coconut.isinstance(command, CreateArchive):  #294 (line in Coconut source)
                pass  #294 (line in Coconut source)
            else:  #294 (line in Coconut source)
                _coconut.match_must_be_total(command)  #294 (line in Coconut source)
        if _coconut.isinstance(command, RunUpdate):  #300 (line in Coconut source)
            _coconut_case_tagged_2 = command.tagged  #300 (line in Coconut source)
            return _do_update(acid, answers, _coconut_case_tagged_2)  #300 (line in Coconut source)
        if _coconut.isinstance(command, RunQuery):  #301 (line in Coconut source)
            _coconut_case_tagged_3 = command.tagged  #301 (line in Coconut source)
            return _answered(queryCold(acid, _coconut_case_tagged_3).__fmap__(ResultOf)).__bind__(  #302 (line in Coconut source)
                lambda response: writeChan(answers, IO.__pure__(response)))  #303 (line in Coconut source)
        if _coconut.isinstance(command, CreateCheckpoint):  #305 (line in Coconut source)
            return _acknowledged(  #305 (line in Coconut source)
                answers, createCheckpoint(acid))  #306 (line in Coconut source)
        if _coconut.isinstance(command, CreateArchive):  #308 (line in Coconut source)
            return _acknowledged(answers, createArchive(acid))  #308 (line in Coconut source)


        raise _coconut.NotImplementedError  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    @_coconut_match_params('3 acid, answers, command', {"acid": 'AcidState[T.Any]', "answers": 'Chan[IO[Response]]', "command": 'Command', "return": 'IO[Unit]'})  #294 (line in Coconut source)
    def _do_command(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #294 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
        if not _coconut_match_check_4:  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acid" not in _coconut_match_kwargs) and ("answers" not in _coconut_match_kwargs):  #300 (line in Coconut source)
                _coconut_match_set_name_acid = _coconut_match_args[0]  #300 (line in Coconut source)
                _coconut_match_set_name_answers = _coconut_match_args[1]  #300 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #300 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, RunUpdate):  #300 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is RunUpdate and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, RunUpdate, 'RunUpdate', 1)  #300 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #300 (line in Coconut source)
                        _coconut_match_set_name_tagged = _coconut_match_temp_20[0]  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_4 = True  #300 (line in Coconut source)
            if _coconut_match_check_4:  #300 (line in Coconut source)
                acid = _coconut_match_set_name_acid  #300 (line in Coconut source)
                answers = _coconut_match_set_name_answers  #300 (line in Coconut source)
                tagged = _coconut_match_set_name_tagged  #300 (line in Coconut source)

                return _coconut_tail_call_of(_do_update)(acid, answers, tagged)  #300 (line in Coconut source)

        if not _coconut_match_check_4:  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acid" not in _coconut_match_kwargs) and ("answers" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                _coconut_match_set_name_acid = _coconut_match_args[0]  #301 (line in Coconut source)
                _coconut_match_set_name_answers = _coconut_match_args[1]  #301 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, RunQuery):  #301 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is RunQuery and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, RunQuery, 'RunQuery', 1)  #301 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_tagged = _coconut_match_temp_22[0]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_4 = True  #301 (line in Coconut source)
            if _coconut_match_check_4:  #301 (line in Coconut source)
                acid = _coconut_match_set_name_acid  #301 (line in Coconut source)
                answers = _coconut_match_set_name_answers  #301 (line in Coconut source)
                tagged = _coconut_match_set_name_tagged  #301 (line in Coconut source)

                return _coconut_tail_call_of(_answered(queryCold(acid, tagged).__fmap__(ResultOf)).__bind__)(  #302 (line in Coconut source)
                    lambda response: writeChan(answers, IO.__pure__(response)))  #303 (line in Coconut source)

        if not _coconut_match_check_4:  #305 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acid" not in _coconut_match_kwargs) and ("answers" not in _coconut_match_kwargs):  #305 (line in Coconut source)
                _coconut_match_set_name_acid = _coconut_match_args[0]  #305 (line in Coconut source)
                _coconut_match_set_name_answers = _coconut_match_args[1]  #305 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, CreateCheckpoint):  #305 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is CreateCheckpoint and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, CreateCheckpoint, 'CreateCheckpoint', 0)  #305 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_4 = True  #305 (line in Coconut source)
            if _coconut_match_check_4:  #305 (line in Coconut source)
                acid = _coconut_match_set_name_acid  #305 (line in Coconut source)
                answers = _coconut_match_set_name_answers  #305 (line in Coconut source)

                return _coconut_tail_call_of(_acknowledged)(  #305 (line in Coconut source)
                    answers, createCheckpoint(acid))  #306 (line in Coconut source)

        if not _coconut_match_check_4:  #308 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("acid" not in _coconut_match_kwargs) and ("answers" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                _coconut_match_set_name_acid = _coconut_match_args[0]  #308 (line in Coconut source)
                _coconut_match_set_name_answers = _coconut_match_args[1]  #308 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, CreateArchive):  #308 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is CreateArchive and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, CreateArchive, 'CreateArchive', 0)  #308 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_4 = True  #308 (line in Coconut source)
            if _coconut_match_check_4:  #308 (line in Coconut source)
                acid = _coconut_match_set_name_acid  #308 (line in Coconut source)
                answers = _coconut_match_set_name_answers  #308 (line in Coconut source)

                return _coconut_tail_call_of(_acknowledged)(answers, createArchive(acid))  #308 (line in Coconut source)



        if _coconut_match_check_4 is False:  #294 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _do_command', _coconut_match_args, _coconut_match_kwargs)  #294 (line in Coconut source)




@_coconut_tco  #311 (line in Coconut source)
def _answered(action: IO[Response]) -> IO[Response]:  #311 (line in Coconut source)
    """An event can fail, but that shouldn't end the connection."""  #312 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    def _coconut_lambda_0(_: Exception):  #313 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(ConnectionFailed())  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Exception": lambda: Exception})  #313 (line in Coconut source)



    return _coconut_tail_call_of(catch)(action, _coconut_lambda_0)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answered)  #311 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _acknowledged(answers: Chan[IO[Response]], action: IO[Unit]) -> IO[Unit]:  #316 (line in Coconut source)
    return _coconut_tail_call_of(_answered(action.__fmap__(lambda _: Acknowledgement())).__bind__)(  #317 (line in Coconut source)
        lambda response: writeChan(answers, IO.__pure__(response)))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acknowledged)  #316 (line in Coconut source)


@do  #322 (line in Coconut source)
@_coconut_lazy_annotated  #323 (line in Coconut source)
async def _do_update(  #323 (line in Coconut source)
    acid: AcidState[T.Any],  #324 (line in Coconut source)
    answers: Chan[IO[Response]],  #325 (line in Coconut source)
    tagged: Tagged  #326 (line in Coconut source)
    ) -> IO[Unit]:  #327 (line in Coconut source)
    """Goes on with the next one before this one is written, so many can be written at once."""  #328 (line in Coconut source)
    mvar: MVar[Response] = await newEmptyMVar  #329 (line in Coconut source)
    failed = await try_(  #330 (line in Coconut source)
        acid.scheduleColdWith(tagged, lambda outcome: putMVar(mvar, _response_to(outcome))))  #331 (line in Coconut source)
    return writeChan(  #333 (line in Coconut source)
        answers,  #334 (line in Coconut source)
        IO.__pure__(ConnectionFailed()) if (isinstance)(failed, Left) else takeMVar(mvar))  #335 (line in Coconut source)



if TYPE_CHECKING:  #339 (line in Coconut source)
    def _response_to(outcome: Either[BaseException, bytes]) -> Response:  #339 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #339 (line in Coconut source)
            if _coconut.isinstance(outcome, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(outcome, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #339 (line in Coconut source)
                pass  #339 (line in Coconut source)
            else:  #339 (line in Coconut source)
                _coconut.match_must_be_total(outcome)  #339 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        if _coconut.isinstance(outcome, Right):  #341 (line in Coconut source)
            bs = _coconut.data_fields_tuple(_coconut.fields_of(Right)(outcome))[0]  #341 (line in Coconut source)
            return ResultOf(bs)  #341 (line in Coconut source)
        if _coconut.isinstance(outcome, Left):  #342 (line in Coconut source)
            return ConnectionFailed()  #342 (line in Coconut source)


        raise _coconut.NotImplementedError  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    @_coconut_match_params('1 outcome', {"outcome": 'Either[BaseException, bytes]', "return": 'Response'})  #339 (line in Coconut source)
    def _response_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
        if not _coconut_match_check_5:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #341 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Right, 'Right', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_28[0]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_5 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #341 (line in Coconut source)
                        _coconut_match_check_5 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Right, 'Right', 1, ())  #341 (line in Coconut source)
            if _coconut_match_check_5:  #341 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #341 (line in Coconut source)

                return ResultOf(bs)  #341 (line in Coconut source)

        if not _coconut_match_check_5:  #342 (line in Coconut source)
            if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #342 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Left, 'Left', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_5 = True  #342 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #342 (line in Coconut source)
                        _coconut_match_check_5 = None  #342 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_29, Left, 'Left', 1, ())  #342 (line in Coconut source)
            if _coconut_match_check_5:  #342 (line in Coconut source)

                return ConnectionFailed()  #342 (line in Coconut source)



        if not _coconut_match_check_5:  #339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response_to', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_0)  #339 (line in Coconut source)




@_coconut_tco  #345 (line in Coconut source)
def _socket_for(address: SockAddr) -> IO[Socket]:  #345 (line in Coconut source)
    return _coconut_tail_call_of(socket)(  #346 (line in Coconut source)
        AF_INET  #347 (line in Coconut source)
        if (isinstance)(address, SockAddrInet)  #348 (line in Coconut source)
        else AF_INET6  #349 (line in Coconut source)
        if (isinstance)(address, SockAddrInet6)  #350 (line in Coconut source)
        else AF_UNIX,  #351 (line in Coconut source)
        Stream,  #352 (line in Coconut source)
        defaultProtocol)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_socket_for)  #345 (line in Coconut source)


@do  #357 (line in Coconut source)
@_coconut_lazy_annotated  #358 (line in Coconut source)
async def _listening(address: SockAddr, s: Socket) -> IO[Socket]:  #358 (line in Coconut source)
    await setSocketOption(s, ReuseAddr, 1)  #359 (line in Coconut source)
    await bind(s, address)  #360 (line in Coconut source)
    await listen(s, maxListenQueue)  #361 (line in Coconut source)
    return IO.__pure__(s)  #362 (line in Coconut source)



def _remove_unix_socket(address: SockAddr) -> Unit:  #365 (line in Coconut source)
    if (isinstance)(address, SockAddrUnix):  #366 (line in Coconut source)
        _os.remove(address.path)  #367 (line in Coconut source)
    return ()  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_unix_socket)  #365 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def acidServerSockAddr(  #371 (line in Coconut source)
    allows: _coconut.typing.Callable[[CommChannel], IO[bool]],  #372 (line in Coconut source)
    address: SockAddr,  #373 (line in Coconut source)
    acid: AcidState[T.Any]  #374 (line in Coconut source)
    ) -> IO[Unit]:  #375 (line in Coconut source)
    """
    acidServerSockAddr :: (CommChannel -> IO Bool) -> SockAddr -> AcidState st -> IO ()
    -- serves a state at some address, until the thread is killed
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #380 (line in Coconut source)
        bracketOnError(_socket_for(address), close, _coconut_partial(_listening, address)),  #381 (line in Coconut source)
        lambda s: (finally_)(close(s), IO(lambda: _remove_unix_socket(address))),  #382 (line in Coconut source)
        lambda s: acidServer_(allows, s, acid))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acidServerSockAddr)  #371 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def acidServer(  #387 (line in Coconut source)
    allows: _coconut.typing.Callable[[CommChannel], IO[bool]],  #388 (line in Coconut source)
    port: int,  #389 (line in Coconut source)
    acid: AcidState[T.Any]  #390 (line in Coconut source)
    ) -> IO[Unit]:  #391 (line in Coconut source)
    """
    acidServer :: (CommChannel -> IO Bool) -> PortNumber -> AcidState st -> IO ()
    -- serves a state at a port of every address of this computer
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(acidServerSockAddr)(allows, SockAddrInet(port, 0), acid)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acidServer)  #387 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def acidServer_(  #399 (line in Coconut source)
    allows: _coconut.typing.Callable[[CommChannel], IO[bool]],  #400 (line in Coconut source)
    listener: Socket,  #401 (line in Coconut source)
    acid: AcidState[T.Any]  #402 (line in Coconut source)
    ) -> IO[Unit]:  #403 (line in Coconut source)
    """
    acidServer' :: (CommChannel -> IO Bool) -> Socket -> AcidState st -> IO ()
    -- given a socket that's listening
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(forever)(try_(accept(listener), OSError).__bind__(lambda accepted: (  #408 (line in Coconut source)
        _serve(allows, acid, _channel(accepted.x[0]))  #409 (line in Coconut source)
        if (isinstance)(accepted, Right)  #410 (line in Coconut source)
        else threadDelay(100000)  #411 (line in Coconut source)
        if _will_pass(accepted.x)  #412 (line in Coconut source)
        else throwIO(accepted.x))))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acidServer_)  #399 (line in Coconut source)


def _will_pass(err: OSError) -> bool:  #417 (line in Coconut source)
    """Whether it can be better soon: the client has gone, or there are too many connections."""  #418 (line in Coconut source)
    return (_coconut.isinstance)(err, ConnectionError) or err.errno in (_errno.EMFILE, _errno.ENFILE)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_will_pass)  #417 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _serve(  #422 (line in Coconut source)
    allows: _coconut.typing.Callable[[CommChannel], IO[bool]],  #423 (line in Coconut source)
    acid: AcidState[T.Any],  #424 (line in Coconut source)
    channel: CommChannel  #425 (line in Coconut source)
    ) -> IO[Unit]:  #426 (line in Coconut source)
    return _coconut_tail_call_of(forkFinally(  #427 (line in Coconut source)
        allows(channel).__bind__(  #428 (line in Coconut source)
            lambda allowed: process(channel, acid) if allowed else IO.__pure__(())),  #429 (line in Coconut source)
        lambda _: channel.ccClose  #431 (line in Coconut source)
        ).__fmap__)(const(()))  #432 (line in Coconut source)


# Clients:


#: what to do with a response, or without one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #422 (line in Coconut source)


if TYPE_CHECKING:  #439 (line in Coconut source)
    _Callback = _coconut.TypeAliasType("_Callback", '_coconut.typing.Callable[[Either[BaseException, Response]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #439 (line in Coconut source)
else:  #439 (line in Coconut source)
    _Callback = _coconut_type_alias('_Callback', '_coconut.typing.Callable[[Either[BaseException, Response]], IO[Unit]]', _coconut.globals())  #439 (line in Coconut source)



class _Remote(_coconut.NamedTuple("_Remote", [("commands", 'TQueue[(_coconut.typing.Tuple[Command, _Callback])]'), ("waiting", 'TQueue[_Callback]'), ("closed", 'TVar[Maybe[BaseException]]')])):  #442 (line in Coconut source)
    """
    What's to be sent, those whose commands have been sent and that wait for
    an answer, and why nothing more can be done, once that's so.
    """  #450 (line in Coconut source)
    __slots__ = ()  #442 (line in Coconut source)
    _coconut_is_data = True  #442 (line in Coconut source)
    __match_args__ = ('commands', 'waiting', 'closed')  #442 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #442 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #442 (line in Coconut source)
    def __eq__(self, other):  #442 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #442 (line in Coconut source)
    def __hash__(self):  #442 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #442 (line in Coconut source)
    if not TYPE_CHECKING:  #442 (line in Coconut source)
        commands: TQueue[(_coconut.typing.Tuple[Command, _Callback])]  #442 (line in Coconut source)
        waiting: TQueue[_Callback]  #442 (line in Coconut source)
        closed: TVar[Maybe[BaseException]]  #442 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #442 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #442 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #442 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #442 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commands, waiting, closed,) = _coconut.data_field_getters(3)  #442 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #442 (line in Coconut source)

    def __repr__(self) -> str:  #451 (line in Coconut source)
        return "<RemoteState>"  #451 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commands', 'waiting', 'closed'))  #451 (line in Coconut source)

@do  #454 (line in Coconut source)
@_coconut_lazy_annotated  #455 (line in Coconut source)
async def _send_next(remote: _Remote, channel: CommChannel) -> IO[Unit]:  #455 (line in Coconut source)
    if TYPE_CHECKING:  #456 (line in Coconut source)
        _coconut_lambda_1 = (  #458 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #457 (line in Coconut source)
                writeTQueue(remote.waiting, callback).__fmap__(lambda _: (command, callback)))) for [command, callback] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #458 (line in Coconut source)
    else:  #456 (line in Coconut source)
        @_coconut_tco  #456 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #456 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #456 (line in Coconut source)
            if TYPE_CHECKING:  #456 (line in Coconut source)
                _coconut_match_set_name_command = _coconut.unmatched  #456 (line in Coconut source)
                _coconut_match_set_name_callback = _coconut.unmatched  #456 (line in Coconut source)
                command = _coconut.unmatched  #456 (line in Coconut source)
                callback = _coconut.unmatched  #456 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #458 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #456 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #456 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((command, callback))', _coconut_match_args, _coconut_match_kwargs)  #456 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_args[0]  #456 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2)):  #456 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((command, callback))', _coconut_match_args, _coconut_match_kwargs)  #456 (line in Coconut source)
            _coconut_match_set_name_command = _coconut_match_temp_31[0]  #456 (line in Coconut source)
            _coconut_match_set_name_callback = _coconut_match_temp_31[1]  #456 (line in Coconut source)
            if _coconut_match_kwargs:  #456 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((command, callback))', _coconut_match_args, _coconut_match_kwargs)  #456 (line in Coconut source)
            command = _coconut_match_set_name_command  #456 (line in Coconut source)
            callback = _coconut_match_set_name_callback  #456 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #456 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((command, callback))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #456 (line in Coconut source)
            return _coconut_tail_call_of(writeTQueue(remote.waiting, callback).__fmap__)(lambda _: (command, callback))  #458 (line in Coconut source)

    command, callback = await atomically(readTQueue(remote.commands).__bind__(  #456 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #457 (line in Coconut source)
            writeTQueue(remote.waiting, callback).__fmap__(lambda _: (command, callback)))) for  #458 (line in Coconut source)
        [command, callback] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #457 (line in Coconut source)
    return channel.ccPut(runPut(_put_command(command)))  #461 (line in Coconut source)



@_coconut_tco  #464 (line in Coconut source)
def _give_response(remote: _Remote, response: Response) -> IO[Unit]:  #464 (line in Coconut source)
    return _coconut_tail_call_of(atomically(readTQueue(remote.waiting)).__bind__)(  #465 (line in Coconut source)
        lambda callback: callback(Right(response)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give_response)  #464 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def _give_up_on(  #470 (line in Coconut source)
    queue: TQueue[T.Any],  #471 (line in Coconut source)
    callback_of: _coconut.typing.Callable[[T.Any], _Callback],  #472 (line in Coconut source)
    err: BaseException  #473 (line in Coconut source)
    ) -> IO[Unit]:  #474 (line in Coconut source)
    return _coconut_tail_call_of(atomically(flushTQueue(queue)).__bind__)(_coconut_lambda_partial(  #475 (line in Coconut source)
        mapM_, lambda x: callback_of(x)(Left(err))))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give_up_on)  #470 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _talk(remote: _Remote, channel: CommChannel) -> IO[Unit]:  #480 (line in Coconut source)
    """Sends commands and gets responses until the connection is lost."""  #481 (line in Coconut source)
    return _coconut_tail_call_of(try_(race_(  #482 (line in Coconut source)
        forever(_send_next(remote, channel)),  #483 (line in Coconut source)
        _receive_all(channel, _get_response, _coconut_partial(_give_response, remote))  #484 (line in Coconut source)
        )).__bind__(lambda _: channel.ccClose).__bind__)(  #485 (line in Coconut source)
        lambda _: _give_up_on(  #486 (line in Coconut source)
            remote.waiting, ident, RemoteConnectionError("the connection was lost")))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talk)  #480 (line in Coconut source)


@do  #492 (line in Coconut source)
@_coconut_lazy_annotated  #493 (line in Coconut source)
async def _connected(reconnect: IO[CommChannel]) -> IO[CommChannel]:  #493 (line in Coconut source)
    """Tries again every second for as long as there's nobody to talk to."""  #494 (line in Coconut source)
    found = await try_(reconnect, OSError)  #495 (line in Coconut source)
    if (isinstance)(found, Right):  #496 (line in Coconut source)
        return IO.__pure__(found.x)  #497 (line in Coconut source)
    await threadDelay(1000000)  #498 (line in Coconut source)
    return _connected(reconnect)  #499 (line in Coconut source)



@_coconut_tco  #502 (line in Coconut source)
def _keep_talking(  #502 (line in Coconut source)
    remote: _Remote,  #503 (line in Coconut source)
    reconnect: IO[CommChannel],  #504 (line in Coconut source)
    channel: CommChannel  #505 (line in Coconut source)
    ) -> IO[T.Any]:  #506 (line in Coconut source)
    return _coconut_tail_call_of(((onException)(_talk(remote, channel), channel.ccClose)).__bind__(  #507 (line in Coconut source)
        lambda _: _connected(reconnect)  #508 (line in Coconut source)
        ).__bind__)(_coconut_partial(_keep_talking, remote, reconnect))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_talking)  #502 (line in Coconut source)


if TYPE_CHECKING:  #512 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    def _finished(remote: _Remote, how: Either[BaseException, T.Any]) -> IO[Unit]:  #512 (line in Coconut source)
        """What happens to commands that come after the thread for the connection has ended."""  #512 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AcidRemoteException, _coconut.typing.cast(AcidRemoteException, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #515 (line in Coconut source)
        if _coconut.isinstance(how, Left) and _coconut.bool():  #515 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(how))[0]  #515 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #515 (line in Coconut source)
            err = _coconut_case_item_0  #515 (line in Coconut source)
            return _shut(remote, err)  #515 (line in Coconut source)
        return _shut(remote, AcidStateClosed("the state is closed"))  #516 (line in Coconut source)


else:  #512 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    @_coconut_match_params('2 remote, how', {"remote": '_Remote', "how": 'Either[BaseException, T.Any]', "return": 'IO[Unit]'})  #512 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #512 (line in Coconut source)
        """What happens to commands that come after the thread for the connection has ended."""  #512 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #512 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #512 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #512 (line in Coconut source)
        if not _coconut_match_check_6:  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("remote" not in _coconut_match_kwargs):  #515 (line in Coconut source)
                _coconut_match_set_name_remote = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #515 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #515 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Left, 'Left', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                    if (_coconut_match_temp_33 is not None) and ((_coconut.isinstance)(_coconut_match_temp_33[0], AcidRemoteException)):  #515 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_33[0]  #515 (line in Coconut source)
                        if not _coconut_match_kwargs:  #515 (line in Coconut source)
                            _coconut_match_check_6 = True  #515 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #515 (line in Coconut source)
                        _coconut_match_check_6 = None  #515 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, Left, 'Left', 1, ())  #515 (line in Coconut source)
            if _coconut_match_check_6:  #515 (line in Coconut source)
                remote = _coconut_match_set_name_remote  #515 (line in Coconut source)
                err = _coconut_match_set_name_err  #515 (line in Coconut source)

                return _coconut_tail_call_of(_shut)(remote, err)  #515 (line in Coconut source)

        if not _coconut_match_check_6:  #516 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("remote" not in _coconut_match_kwargs):  #516 (line in Coconut source)
                _coconut_match_set_name_remote = _coconut_match_args[0]  #516 (line in Coconut source)
                if not _coconut_match_kwargs:  #516 (line in Coconut source)
                    _coconut_match_check_6 = True  #516 (line in Coconut source)
            if _coconut_match_check_6:  #516 (line in Coconut source)
                remote = _coconut_match_set_name_remote  #516 (line in Coconut source)

                return _coconut_tail_call_of(_shut)(remote, AcidStateClosed("the state is closed"))  #516 (line in Coconut source)



        if not _coconut_match_check_6:  #512 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_1)  #512 (line in Coconut source)




@do  #519 (line in Coconut source)
@_coconut_lazy_annotated  #520 (line in Coconut source)
async def _shut(remote: _Remote, err: BaseException) -> IO[Unit]:  #520 (line in Coconut source)
    await atomically(writeTVar(remote.closed, Just(err)))  #521 (line in Coconut source)
    await _give_up_on(remote.waiting, ident, err)  #522 (line in Coconut source)
    return _give_up_on(remote.commands, _coconut.operator.itemgetter((1)), err)  #523 (line in Coconut source)



@_coconut_tco  #526 (line in Coconut source)
def _ask(remote: _Remote, command: Command, callback: _Callback) -> IO[Unit]:  #526 (line in Coconut source)
    return _coconut_tail_call_of(atomically(readTVar(remote.closed).__bind__(lambda why: (  #527 (line in Coconut source)
        STM.__pure__(why)  #528 (line in Coconut source)
        if (isinstance)(why, Just)  #529 (line in Coconut source)
        else writeTQueue(remote.commands, (command, callback)).__fmap__(lambda _: nothing)  #530 (line in Coconut source)
        ))).__bind__)(  #531 (line in Coconut source)
        lambda why: throwIO(why.x) if (isinstance)(why, Just) else IO.__pure__(()))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #526 (line in Coconut source)


@do  #536 (line in Coconut source)
@_coconut_lazy_annotated  #537 (line in Coconut source)
async def _answer_to(  #537 (line in Coconut source)
    remote: _Remote,  #538 (line in Coconut source)
    command: Command  #539 (line in Coconut source)
    ) -> IO[Either[BaseException, Response]]:  #540 (line in Coconut source)
    mvar: MVar[Either[BaseException, Response]] = await newEmptyMVar  #541 (line in Coconut source)
    await _ask(remote, command, _coconut_partial(putMVar, mvar))  #542 (line in Coconut source)
    return takeMVar(mvar)  #543 (line in Coconut source)



if TYPE_CHECKING:  #546 (line in Coconut source)
    @_coconut_tco  #546 (line in Coconut source)
    def _result_of(answer: Either[BaseException, Response]) -> Either[BaseException, bytes]:  #546 (line in Coconut source)
        """The bytes in a response, or why there are none."""  #546 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #546 (line in Coconut source)
            if _coconut.isinstance(answer, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(answer, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #546 (line in Coconut source)
                pass  #546 (line in Coconut source)
            else:  #546 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #546 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #549 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #551 (line in Coconut source)
        if _coconut.isinstance(answer, Left):  #549 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(answer))[0]  #549 (line in Coconut source)
            return Left(err)  #549 (line in Coconut source)
        if _coconut.isinstance(answer, Right) and _coconut.bool():  #550 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(answer))[0]  #550 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ResultOf)  #550 (line in Coconut source)
            bs = _coconut_case_item_1.result  #550 (line in Coconut source)
            return Right(bs)  #550 (line in Coconut source)
        if _coconut.isinstance(answer, Right):  #551 (line in Coconut source)
            return Left(RemoteConnectionError("the event failed on the server"))  #551 (line in Coconut source)


        raise _coconut.NotImplementedError  #546 (line in Coconut source)
else:  #546 (line in Coconut source)
    @_coconut_tco  #546 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'Either[BaseException, Response]', "return": 'Either[BaseException, bytes]'})  #546 (line in Coconut source)
    def _result_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #546 (line in Coconut source)
        """The bytes in a response, or why there are none."""  #546 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #546 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #546 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #546 (line in Coconut source)
        if not TYPE_CHECKING:  #546 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_sentinel  #546 (line in Coconut source)
        if not _coconut_match_check_7:  #549 (line in Coconut source)
            if _coconut_match_args_len == 1:  #549 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #549 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #549 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Left, 'Left', 1)  # type: _coconut_matched_fields  #549 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #549 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_36[0]  #549 (line in Coconut source)
                        if not _coconut_match_kwargs:  #549 (line in Coconut source)
                            _coconut_match_check_7 = True  #549 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #549 (line in Coconut source)
                        _coconut_match_check_7 = None  #549 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_35, Left, 'Left', 1, ())  #549 (line in Coconut source)
            if _coconut_match_check_7:  #549 (line in Coconut source)
                err = _coconut_match_set_name_err  #549 (line in Coconut source)

                return _coconut_tail_call_of(Left)(err)  #549 (line in Coconut source)

        if not _coconut_match_check_7:  #550 (line in Coconut source)
            if not TYPE_CHECKING:  #550 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 1 else False  #550 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #550 (line in Coconut source)
                if _coconut_match_args_len == 1:  #550 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #550 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_37, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #550 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_37, Right, 'Right', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #550 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_34[0]  #550 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_38, ResultOf):  #550 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is ResultOf and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, ResultOf, 'ResultOf', 1)  #550 (line in Coconut source)
                                if _coconut_match_temp_39 is not None:  #550 (line in Coconut source)
                                    _coconut_match_set_name_bs = _coconut_match_temp_39[0]  #550 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #550 (line in Coconut source)
                                        _coconut_match_check_7 = True  #550 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #550 (line in Coconut source)
                            _coconut_match_check_7 = None  #550 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_37, Right, 'Right', 1, ())  #550 (line in Coconut source)
                if _coconut_match_check_7:  #550 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #550 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(bs)  #550 (line in Coconut source)

        if not _coconut_match_check_7:  #551 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #551 (line in Coconut source)
                if _coconut_match_args_len == 1:  #551 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #551 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_40, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #551 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_34 is not _coconut_match_temp_40 else _coconut_match_temp_40  # type: _coconut_matched_fields  #551 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #551 (line in Coconut source)
                            if not _coconut_match_kwargs:  #551 (line in Coconut source)
                                _coconut_match_check_7 = True  #551 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #551 (line in Coconut source)
                            _coconut_match_check_7 = None  #551 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_40, Right, 'Right', 1, ())  #551 (line in Coconut source)
                if _coconut_match_check_7:  #551 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(RemoteConnectionError("the event failed on the server"))  #551 (line in Coconut source)



        if not _coconut_match_check_7:  #546 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_2)  #546 (line in Coconut source)




@do  #554 (line in Coconut source)
@_coconut_lazy_annotated  #555 (line in Coconut source)
async def _query_cold(remote: _Remote, tagged: Tagged) -> IO[bytes]:  #555 (line in Coconut source)
    answer = await _answer_to(remote, RunQuery(tagged))  #556 (line in Coconut source)
    return (  #557 (line in Coconut source)
        # (asking again does no harm)
        _query_cold(remote, tagged)  #559 (line in Coconut source)
        if (isinstance)(answer, Left) and (_coconut.isinstance)(answer.x, RemoteConnectionError)  #560 (line in Coconut source)
        else either(throwIO, IO.__pure__, _result_of(answer)))  #561 (line in Coconut source)



@do  #565 (line in Coconut source)
@_coconut_lazy_annotated  #566 (line in Coconut source)
async def _wait_for(remote: _Remote, command: Command) -> IO[Unit]:  #566 (line in Coconut source)
    answer = await _answer_to(remote, command)  #567 (line in Coconut source)
    return IO.__pure__(()) if answer == Right(Acknowledgement()) else throwIO(  #568 (line in Coconut source)
        answer.x  #569 (line in Coconut source)
        if (isinstance)(answer, Left)  #570 (line in Coconut source)
        else RemoteConnectionError("it failed on the server"))  #571 (line in Coconut source)



@_coconut_tco  #575 (line in Coconut source)
def _schedule_cold(remote: _Remote, tagged: Tagged, done: Outcome[bytes]) -> IO[Unit]:  #575 (line in Coconut source)
    return _coconut_tail_call_of(_ask)(remote, RunUpdate(tagged), _coconut_base_compose(_result_of, (done, 0, False)))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule_cold)  #575 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def _decode_result(methods: MethodMap, tag: str, bs: bytes) -> T.Any:  #579 (line in Coconut source)
    return _coconut_tail_call_of(_right)(  #580 (line in Coconut source)
        "Data.Acid.Remote",  #581 (line in Coconut source)
        _lookup(methods, tag).serialiser.resultSerialiser.serialiserDecode(bs))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_result)  #579 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def _encoded(methods: MethodMap, m: T.Any, kind: T.Any) -> IO[Tagged]:  #586 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _encode(methods, _event_of(m, kind)))  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #586 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def _encode(methods: MethodMap, event: Event) -> Tagged:  #590 (line in Coconut source)
    _lookup(methods, event.method.tag)  #591 (line in Coconut source)
    return _coconut_tail_call_of(event.encoded)()  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode)  #590 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def _schedule_hot(  #595 (line in Coconut source)
    remote: _Remote,  #596 (line in Coconut source)
    methods: MethodMap,  #597 (line in Coconut source)
    m: Update[T.Any, T.Any],  #598 (line in Coconut source)
    done: Outcome[T.Any]  #599 (line in Coconut source)
    ) -> IO[Unit]:  #600 (line in Coconut source)
    return _coconut_tail_call_of(_encoded(methods, m, Update).__bind__)(lambda tagged: _schedule_cold(  #601 (line in Coconut source)
        remote,  #602 (line in Coconut source)
        tagged,  #603 (line in Coconut source)
        lambda outcome: try_(  #604 (line in Coconut source)
            either(  #605 (line in Coconut source)
                throwIO, lambda bs: IO(lambda: _decode_result(methods, tagged[0], bs)), outcome),  #606 (line in Coconut source)
            BaseException  #608 (line in Coconut source)
        ).__bind__(done)))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule_hot)  #595 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _query_hot(  #613 (line in Coconut source)
    remote: _Remote,  #614 (line in Coconut source)
    methods: MethodMap,  #615 (line in Coconut source)
    m: Query[T.Any, T.Any]  #616 (line in Coconut source)
    ) -> IO[T.Any]:  #617 (line in Coconut source)
    return _coconut_tail_call_of(_encoded(methods, m, Query).__bind__)(lambda tagged: (  #618 (line in Coconut source)
        _query_cold(remote, tagged).__bind__(  #619 (line in Coconut source)
            lambda bs: IO(lambda: _decode_result(methods, tagged[0], bs)))))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_hot)  #613 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def _close(remote: _Remote, thread: ThreadId) -> IO[Unit]:  #625 (line in Coconut source)
    return _coconut_tail_call_of(killThread(thread).__bind__)(lambda _: atomically(  #626 (line in Coconut source)
        readTVar(remote.closed).__bind__(lambda why: check((isinstance)(why, Just)))))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #625 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #632 (line in Coconut source)

@do  #631 (line in Coconut source)
@_coconut_lazy_annotated  #632 (line in Coconut source)
async def processRemoteState(  #632 (line in Coconut source)
    reconnect: IO[CommChannel],  #633 (line in Coconut source)
    example:  #634 (line in Coconut source)
    _coconut_typevar_S_0) -> IO[AcidState[_coconut_typevar_S_0]]:  #635 (line in Coconut source)
    """
    processRemoteState :: IsAcidic st => IO CommChannel -> IO (AcidState st)
    -- a state at the other end of a channel, given what connects to it, also
    --  again if the connection is lost, and any value of the state's type
    """  #640 (line in Coconut source)
    commands: TQueue[(_coconut.typing.Tuple[Command, _Callback])] = await newTQueueIO  #641 (line in Coconut source)
    waiting: TQueue[_Callback] = await newTQueueIO  #642 (line in Coconut source)
    closed: TVar[Maybe[BaseException]] = await newTVarIO(nothing)  #643 (line in Coconut source)
    remote = _Remote(commands, waiting, closed)  #644 (line in Coconut source)
    methods = acidEvents(example)  #645 (line in Coconut source)
    channel = await _connected(reconnect)  #646 (line in Coconut source)
    thread = await forkFinally(  #647 (line in Coconut source)
        _keep_talking(remote, reconnect, channel), _coconut_partial(_finished, remote))  #648 (line in Coconut source)
    return IO.__pure__(AcidState(  #650 (line in Coconut source)
        scheduleWith=_coconut_partial(_schedule_hot, remote, methods),  #651 (line in Coconut source)
        scheduleColdWith=_coconut_partial(_schedule_cold, remote),  #652 (line in Coconut source)
        queryWith=_coconut_partial(_query_hot, remote, methods),  #653 (line in Coconut source)
        queryCold=_coconut_partial(_query_cold, remote),  #654 (line in Coconut source)
        checkpoint=_wait_for(remote, CreateCheckpoint()),  #655 (line in Coconut source)
        archive=_wait_for(remote, CreateArchive()),  #656 (line in Coconut source)
        close=_close(remote, thread),  #657 (line in Coconut source)
        acidSubState=remote))  #658 (line in Coconut source)



_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #662 (line in Coconut source)

@_coconut_tco  #669 (line in Coconut source)
def openRemoteStateSockAddr(  #662 (line in Coconut source)
    authenticate: _coconut.typing.Callable[[CommChannel], IO[Unit]],  #663 (line in Coconut source)
    address: SockAddr,  #664 (line in Coconut source)
    example:  #665 (line in Coconut source)
    _coconut_typevar_S_1) -> IO[AcidState[_coconut_typevar_S_1]]:  #666 (line in Coconut source)
    """
    openRemoteStateSockAddr :: IsAcidic st => (CommChannel -> IO ()) -> SockAddr -> IO (AcidState st)
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(processRemoteState)(  #670 (line in Coconut source)
        bracketOnError(_socket_for(address), close, lambda s: (  #671 (line in Coconut source)
            connect(s, address)  #672 (line in Coconut source)
            .__bind__(lambda _: authenticate(_channel(s)))  #673 (line in Coconut source)
            .__fmap__(lambda _: _channel(s)))),  #674 (line in Coconut source)
        example)  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openRemoteStateSockAddr)  #662 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #680 (line in Coconut source)

@_coconut_tco  #693 (line in Coconut source)
def openRemoteState(  #680 (line in Coconut source)
    authenticate: _coconut.typing.Callable[[CommChannel], IO[Unit]],  #681 (line in Coconut source)
    host: str,  #682 (line in Coconut source)
    port: int,  #683 (line in Coconut source)
    example:  #684 (line in Coconut source)
    _coconut_typevar_S_2) -> IO[AcidState[_coconut_typevar_S_2]]:  #685 (line in Coconut source)
    """
    openRemoteState :: IsAcidic st => (CommChannel -> IO ()) -> HostName -> PortNumber -> IO (AcidState st)
    -- the state of a program that uses acidServer, for which this waits if
    --  it isn't there yet. The last argument is any value of the state's
    --  type, to say what type that is. A query that a lost connection got in
    --  the way of is done again, but an update gives a RemoteConnectionError,
    --  since it isn't known whether it was done.
    """  #693 (line in Coconut source)
    return _coconut_tail_call_of(getAddrInfo(  #694 (line in Coconut source)
        Just(AddrInfo(addrFamily=AF_INET, addrSocketType=Stream)),  #695 (line in Coconut source)
        Just(host),  #696 (line in Coconut source)
        Just(str(port))  #697 (line in Coconut source)
        ).__bind__)(  #698 (line in Coconut source)
        lambda found: openRemoteStateSockAddr(authenticate, found[0].addrAddress, example))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openRemoteState)  #680 (line in Coconut source)


__all__ = [  #703 (line in Coconut source)
    "CommChannel",  #704 (line in Coconut source)
    "AcidRemoteException",  #705 (line in Coconut source)
    "RemoteConnectionError",  #706 (line in Coconut source)
    "AcidStateClosed",  #707 (line in Coconut source)
    "SerializeError",  #708 (line in Coconut source)
    "AuthenticationError",  #709 (line in Coconut source)
    "skipAuthenticationCheck",  #710 (line in Coconut source)
    "skipAuthenticationPerform",  #711 (line in Coconut source)
    "sharedSecretCheck",  #712 (line in Coconut source)
    "sharedSecretPerform",  #713 (line in Coconut source)
    "process",  #714 (line in Coconut source)
    "acidServer",  #715 (line in Coconut source)
    "acidServer_",  #716 (line in Coconut source)
    "acidServerSockAddr",  #717 (line in Coconut source)
    "openRemoteState",  #718 (line in Coconut source)
    "openRemoteStateSockAddr",  #719 (line in Coconut source)
    "processRemoteState"]  #720 (line in Coconut source)
