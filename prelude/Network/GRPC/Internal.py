#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x294c06ab

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Network/GRPC/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Internal: the two halves of a call, which are the same for a
client and a server (the grapesy package's Network.GRPC.Util.Session).

Messages are sent by the thread that sends them, and read by the one that wants
them, with what HTTP/2 gives a body's function and a request's handler. So
those only keep the stream open, until everything is sent, or nobody wants any
more of it.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #16 (line in Coconut source)
from prelude.Control.Exception import mask_  #17 (line in Coconut source)
from prelude.Control.Exception import throwIO  #17 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #18 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #18 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #18 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #18 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #18 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #27 (line in Coconut source)
from prelude.Data.IORef import IORef  #28 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #28 (line in Coconut source)
from prelude.Data.IORef import newIORef  #28 (line in Coconut source)
from prelude.Data.IORef import readIORef  #28 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #28 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import Compression  #29 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import InboundMeta  #30 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import OutboundMeta  #30 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import buildMessage  #30 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import parseMessage  #30 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcException  #33 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcInternal  #33 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyIface  #34 (line in Coconut source)


# What goes wrong:


class ProtocolException(Exception):  #40 (line in Coconut source)
    """
    data ProtocolException rpc = TooFewInputs
                               | TooManyInputs (Input rpc)
                               | TooFewOutputs (ResponseTrailingMetadata rpc)
                               | TooManyOutputs (Output rpc)
                               | UnexpectedTrailersOnly (ResponseTrailingMetadata rpc)
    -- an exception: there weren't as many messages as somebody counted on
    """  #48 (line in Coconut source)


class TooFewInputs(ProtocolException):  #51 (line in Coconut source)
    """TooFewInputs :: ProtocolException rpc"""  #52 (line in Coconut source)


class TooManyInputs(ProtocolException):  #55 (line in Coconut source)
    """TooManyInputs :: Input rpc -> ProtocolException rpc"""  #56 (line in Coconut source)


class TooFewOutputs(ProtocolException):  #59 (line in Coconut source)
    """TooFewOutputs :: ResponseTrailingMetadata rpc -> ProtocolException rpc"""  #60 (line in Coconut source)


class TooManyOutputs(ProtocolException):  #63 (line in Coconut source)
    """TooManyOutputs :: Output rpc -> ProtocolException rpc"""  #64 (line in Coconut source)


class UnexpectedTrailersOnly(ProtocolException):  #67 (line in Coconut source)
    """UnexpectedTrailersOnly :: ResponseTrailingMetadata rpc -> ProtocolException rpc"""  #68 (line in Coconut source)


class SendAfterFinal(Exception):  #71 (line in Coconut source)
    """
    data SendAfterFinal = SendAfterFinal
    -- an exception: something was sent after what was said to be the last thing
    """  #75 (line in Coconut source)


class RecvAfterFinal(Exception):  #78 (line in Coconut source)
    """
    data RecvAfterFinal = RecvAfterFinal
    -- an exception: something was read after the end
    """  #82 (line in Coconut source)


class CallSetupUnsupportedCompression(Exception):  #85 (line in Coconut source)
    """
    CallSetupUnsupportedCompression :: CompressionId -> CallSetupFailure
    -- an exception: the other side compresses in a way that it wasn't offered
    """  #89 (line in Coconut source)


# What's sent:


# (what a body's function is given, once it's called)
# (that the function can return, with whether everything was sent)
class Outgoing(_coconut.NamedTuple("Outgoing", [("iface", 'TVar[Maybe[OutBodyIface]]'), ("isFinal", 'IORef[bool]'), ("isOver", 'TVar[Maybe[bool]]')])):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('iface', 'isFinal', 'isOver')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        iface: TVar[Maybe[OutBodyIface]]  #95 (line in Coconut source)
        isFinal: IORef[bool]  #95 (line in Coconut source)
        isOver: TVar[Maybe[bool]]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (iface, isFinal, isOver,) = _coconut.data_field_getters(3)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('iface', 'isFinal', 'isOver'))  #95 (line in Coconut source)


_NO_IFACE: Maybe[OutBodyIface] = Nothing()  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
_NOT_OVER: Maybe[bool] = Nothing()  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


@do  #108 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
async def newOutgoing() -> IO[Outgoing]:  #109 (line in Coconut source)
    iface = await newTVarIO(_NO_IFACE)  #110 (line in Coconut source)
    isFinal = await newIORef(False)  #111 (line in Coconut source)
    isOver = await newTVarIO(_NOT_OVER)  #112 (line in Coconut source)
    return IO.__pure__(Outgoing(iface, isFinal, isOver))  #113 (line in Coconut source)



@do  #116 (line in Coconut source)
@_coconut_lazy_annotated  #117 (line in Coconut source)
async def sendingBody(out: Outgoing, iface: OutBodyIface) -> IO[T.Any]:  #117 (line in Coconut source)
    """The body's function: others send, for as long as it runs."""  #118 (line in Coconut source)
    await atomically(writeTVar(out.iface, Just(iface)))  #119 (line in Coconut source)
    isWhole = await atomically(_whether_over(out))  #120 (line in Coconut source)
    return IO.__pure__(()) if isWhole else iface.outBodyCancel(nothing)  #121 (line in Coconut source)



@do  #124 (line in Coconut source)
@_coconut_lazy_annotated  #125 (line in Coconut source)
async def _whether_over(out: Outgoing) -> STM[bool]:  #125 (line in Coconut source)
    isOver = await readTVar(out.isOver)  #126 (line in Coconut source)
    return STM.__pure__(isOver.x) if (isinstance)(isOver, Just) else STM.__empty__()  #127 (line in Coconut source)



@do  #130 (line in Coconut source)
@_coconut_lazy_annotated  #131 (line in Coconut source)
async def stopSending(out: Outgoing, isWhole: bool) -> STM[T.Any]:  #131 (line in Coconut source)
    """Lets the body's function return, if nothing else did before."""  #132 (line in Coconut source)
    before = await readTVar(out.isOver)  #133 (line in Coconut source)
    return (  #134 (line in Coconut source)
        writeTVar(out.isOver, Just(isWhole))  #135 (line in Coconut source)
        if (isinstance)(before, Nothing)  #136 (line in Coconut source)
        else STM.__pure__(()))  #137 (line in Coconut source)



@do  #141 (line in Coconut source)
@_coconut_lazy_annotated  #142 (line in Coconut source)
async def _sending_to(out: Outgoing, failed: STM[OutBodyIface]) -> STM[OutBodyIface]:  #142 (line in Coconut source)
    iface = await readTVar(out.iface)  #143 (line in Coconut source)
    return STM.__pure__(iface.x) if (isinstance)(iface, Just) else failed  #144 (line in Coconut source)



@do  #147 (line in Coconut source)
@_coconut_lazy_annotated  #148 (line in Coconut source)
async def sendBytes(  #148 (line in Coconut source)
    out: Outgoing,  #149 (line in Coconut source)
    failed: STM[T.Any],  #150 (line in Coconut source)
    data: bytes,  #151 (line in Coconut source)
    isLast: bool  #152 (line in Coconut source)
    ) -> IO[Unit]:  #153 (line in Coconut source)
    """
    Sends bytes, once it's possible, or the STM throws an exception. That it's
    the last thing is noted before it's sent, since that can be interrupted.
    """  #157 (line in Coconut source)
    if await readIORef(out.isFinal):  #158 (line in Coconut source)
        return throwIO(SendAfterFinal())  #159 (line in Coconut source)
    iface = await atomically(_sending_to(out, failed))  #160 (line in Coconut source)
    if not isLast:  #161 (line in Coconut source)
        return iface.outBodyPush(byteString(data))  #162 (line in Coconut source)
    await writeIORef(out.isFinal, True)  #163 (line in Coconut source)
    await iface.outBodyPushFinal(byteString(data))  #164 (line in Coconut source)
    await atomically(stopSending(out, True))  #165 (line in Coconut source)
    return IO.__pure__(())  #166 (line in Coconut source)



@_coconut_tco  #169 (line in Coconut source)
def sendMessage(  #169 (line in Coconut source)
    out: Outgoing,  #170 (line in Coconut source)
    failed: STM[T.Any],  #171 (line in Coconut source)
    compression: Compression,  #172 (line in Coconut source)
    meta: OutboundMeta,  #173 (line in Coconut source)
    message: bytes,  #174 (line in Coconut source)
    isLast: bool  #175 (line in Coconut source)
    ) -> IO[Unit]:  #176 (line in Coconut source)
    return _coconut_tail_call_of(sendBytes)(  #176 (line in Coconut source)
        out, failed, buildMessage(compression, meta, message), isLast)  #177 (line in Coconut source)


# What's received:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMessage)  #169 (line in Coconut source)


class _Received(_coconut.NamedTuple("_Received", [("pieces", 'T.Tuple[bytes, ...]'), ("size", 'int'), ("isOver", 'bool'), ("isTold", 'bool')])):  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    __slots__ = ()  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    _coconut_is_data = True  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    __match_args__ = ('pieces', 'size', 'isOver', 'isTold')  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    def __eq__(self, other):  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    def __hash__(self):  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    if not TYPE_CHECKING:  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        pieces: T.Tuple[bytes, ...]  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        size: int  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        isOver: bool  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        isTold: bool  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pieces, size, isOver, isTold,) = _coconut.data_field_getters(4)  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    def __new__(cls,  #184 (line in Coconut source)
        # (pieces that haven't been put together, and how long they are)
        pieces: T.Tuple[bytes, ...]=(),  #186 (line in Coconut source)
        size: int=0,  #187 (line in Coconut source)
        isOver: bool=False,  # that nothing else comes  #188 (line in Coconut source)
        isTold: bool=False):  # that somebody has been told so  #189 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pieces, size, isOver, isTold))  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    if not TYPE_CHECKING:  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
        _field_defaults = {"pieces": __new__.__defaults__[0], "size": __new__.__defaults__[1], "isOver": __new__.__defaults__[2], "isTold": __new__.__defaults__[3]}  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pieces', 'size', 'isOver', 'isTold'))  # that nothing else comes  # that somebody has been told so  #184 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  # what there is to know at the end  #193 (line in Coconut source)
if TYPE_CHECKING:  # what there is to know at the end  #193 (line in Coconut source)
    class _coconut_data_fields_Incoming(_coconut.typing.Tuple['Compression', 'IO[(_coconut.typing.Tuple[bytes, bool])]', 'IO[_coconut_typevar_E_0]', 'MVar[Unit]', 'IORef[_Received]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0]):  # what there is to know at the end  #193 (line in Coconut source)
        __match_args__ = ('compression', 'chunk', 'end', 'lock', 'received')  # what there is to know at the end  #193 (line in Coconut source)
        def __new__(cls,  #193 (line in Coconut source)
            compression: 'Compression',  #194 (line in Coconut source)
            chunk: 'IO[(_coconut.typing.Tuple[bytes, bool])]',  #195 (line in Coconut source)
            end: 'IO[_coconut_typevar_E_0]',  # what there is to know at the end  #196 (line in Coconut source)
            lock: 'MVar[Unit]',  #197 (line in Coconut source)
            received: 'IORef[_Received]'):  #198 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  # what there is to know at the end  #193 (line in Coconut source)
        @_coconut.property  # what there is to know at the end  #193 (line in Coconut source)
        def compression(self) -> 'Compression':  # what there is to know at the end  #193 (line in Coconut source)
            raise _coconut.NotImplementedError()  # what there is to know at the end  #193 (line in Coconut source)
        @_coconut.property  # what there is to know at the end  #193 (line in Coconut source)
        def chunk(self) -> 'IO[(_coconut.typing.Tuple[bytes, bool])]':  # what there is to know at the end  #193 (line in Coconut source)
            raise _coconut.NotImplementedError()  # what there is to know at the end  #193 (line in Coconut source)
        @_coconut.property  # what there is to know at the end  #193 (line in Coconut source)
        def end(self) -> 'IO[_coconut_typevar_E_0]':  # what there is to know at the end  #193 (line in Coconut source)
            raise _coconut.NotImplementedError()  # what there is to know at the end  #193 (line in Coconut source)
        @_coconut.property  # what there is to know at the end  #193 (line in Coconut source)
        def lock(self) -> 'MVar[Unit]':  # what there is to know at the end  #193 (line in Coconut source)
            raise _coconut.NotImplementedError()  # what there is to know at the end  #193 (line in Coconut source)
        @_coconut.property  # what there is to know at the end  #193 (line in Coconut source)
        def received(self) -> 'IORef[_Received]':  # what there is to know at the end  #193 (line in Coconut source)
            raise _coconut.NotImplementedError()  # what there is to know at the end  #193 (line in Coconut source)
else:  # what there is to know at the end  #193 (line in Coconut source)
    class _coconut_data_fields_Incoming(_coconut.NamedTuple("Incoming", [("compression", 'Compression'), ("chunk", 'IO[(_coconut.typing.Tuple[bytes, bool])]'), ("end", 'IO[_coconut_typevar_E_0]'), ("lock", 'MVar[Unit]'), ("received", 'IORef[_Received]')]), _coconut.typing.Generic[_coconut_typevar_E_0]):  # what there is to know at the end  #193 (line in Coconut source)
        __slots__ = ()  # what there is to know at the end  #193 (line in Coconut source)
class Incoming(_coconut_data_fields_Incoming[_coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_E_0]):  # what there is to know at the end  #193 (line in Coconut source)
    __slots__ = ()  # what there is to know at the end  #193 (line in Coconut source)
    _coconut_is_data = True  # what there is to know at the end  #193 (line in Coconut source)
    __match_args__ = ('compression', 'chunk', 'end', 'lock', 'received')  # what there is to know at the end  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # what there is to know at the end  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # what there is to know at the end  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # what there is to know at the end  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # what there is to know at the end  #193 (line in Coconut source)
    def __eq__(self, other):  # what there is to know at the end  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # what there is to know at the end  #193 (line in Coconut source)
    def __hash__(self):  # what there is to know at the end  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # what there is to know at the end  #193 (line in Coconut source)
    if not TYPE_CHECKING:  # what there is to know at the end  #193 (line in Coconut source)
        compression: Compression  # what there is to know at the end  #193 (line in Coconut source)
        chunk: IO[(_coconut.typing.Tuple[bytes, bool])]  # what there is to know at the end  #193 (line in Coconut source)
        end: IO[_coconut_typevar_E_0]  # what there is to know at the end  #193 (line in Coconut source)
        lock: MVar[Unit]  # what there is to know at the end  #193 (line in Coconut source)
        received: IORef[_Received]  # what there is to know at the end  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # what there is to know at the end  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # what there is to know at the end  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # what there is to know at the end  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # what there is to know at the end  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # what there is to know at the end  #193 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  # what there is to know at the end  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compression, chunk, end, lock, received,) = _coconut.data_field_getters(5)  # what there is to know at the end  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # what there is to know at the end  #193 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compression', 'chunk', 'end', 'lock', 'received'))  # what there is to know at the end  #193 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #203 (line in Coconut source)

@do  #202 (line in Coconut source)
@_coconut_lazy_annotated  #203 (line in Coconut source)
async def newIncoming(  #203 (line in Coconut source)
    compression: Compression,  #204 (line in Coconut source)
    chunk: IO[(_coconut.typing.Tuple[bytes, bool])],  #205 (line in Coconut source)
    end: IO[_coconut_typevar_E_1]  #206 (line in Coconut source)
    ) -> IO[Incoming[_coconut_typevar_E_1]]:  #207 (line in Coconut source)
    lock = await newMVar(())  #208 (line in Coconut source)
    received = await newIORef(_Received())  #209 (line in Coconut source)
    return IO.__pure__(Incoming(compression, chunk, end, lock, received))  #210 (line in Coconut source)



def _needed(received: _Received) -> int:  #213 (line in Coconut source)
    """How long the next message is, as far as that's known."""  #214 (line in Coconut source)
    start = received.pieces[0] if received.pieces else b""  #215 (line in Coconut source)
    return 5 + int.from_bytes(start[1:5], "big") if len(start) >= 5 else 5  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needed)  #213 (line in Coconut source)


def _with_chunk(chunk: bytes, isLast: bool, received: _Received) -> _Received:  #219 (line in Coconut source)
    pieces = received.pieces + ((chunk,) if chunk else ())  #220 (line in Coconut source)
    # (so that the first one says how long a message is)
    joined = (  #222 (line in Coconut source)
        (b"".join(pieces),) if len(pieces) > 1 and len(pieces[0]) < 5 else pieces)  #223 (line in Coconut source)
    return _Received(joined, received.size + len(chunk), isLast, received.isTold)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_chunk)  #219 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _read(incoming: Incoming[T.Any]) -> IO[T.Any]:  #228 (line in Coconut source)
    # (an exception can't arrive after something has been taken off the stream,
    #  and before it's here)
    return _coconut_tail_call_of(mask_)(incoming.chunk.__bind__(lambda read: modifyIORef(  #231 (line in Coconut source)
        incoming.received, _coconut_partial(_with_chunk, read[0], read[1]))))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #228 (line in Coconut source)


@do  #236 (line in Coconut source)
@_coconut_lazy_annotated  #237 (line in Coconut source)
async def _next(incoming: Incoming[T.Any]) -> IO[Maybe[(_coconut.typing.Tuple[InboundMeta, bytes])]]:  #237 (line in Coconut source)
    received = await readIORef(incoming.received)  #238 (line in Coconut source)
    if received.size < _needed(received) and not received.isOver:  #239 (line in Coconut source)
        await _read(incoming)  #240 (line in Coconut source)
        return _next(incoming)  #241 (line in Coconut source)
    if received.size == 0:  #242 (line in Coconut source)
        return IO.__pure__(nothing)  #243 (line in Coconut source)
    parsed = parseMessage(incoming.compression, b"".join(received.pieces))  #244 (line in Coconut source)
    if (isinstance)(parsed, Nothing):  #245 (line in Coconut source)
        return throwIO(GrpcException(  #246 (line in Coconut source)
            GrpcInternal(), Just("The stream ended in the middle of a message")))  #247 (line in Coconut source)
    result, rest = parsed.x  #249 (line in Coconut source)
    await writeIORef(incoming.received, received._replace(  #250 (line in Coconut source)
        pieces=(rest,) if rest else (), size=len(rest)))  #251 (line in Coconut source)
    _coconut_case_match_to_0 = result  #253 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #254 (line in Coconut source)
    if TYPE_CHECKING:  #254 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #254 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #254 (line in Coconut source)
        message = _coconut.unmatched  #254 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #254 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #254 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_0[0]  #254 (line in Coconut source)
            _coconut_case_match_check_0 = True  #254 (line in Coconut source)
    if _coconut_case_match_check_0:  #254 (line in Coconut source)
        message = _coconut_match_set_name_message  #254 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #254 (line in Coconut source)
        return IO.__pure__(Just(message))  #255 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #256 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut.unmatched  #256 (line in Coconut source)
            reason = _coconut.unmatched  #256 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #256 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #256 (line in Coconut source)
                _coconut_match_set_name_reason = _coconut_match_temp_1[0]  #256 (line in Coconut source)
                _coconut_case_match_check_0 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_0:  #256 (line in Coconut source)
            reason = _coconut_match_set_name_reason  #256 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #256 (line in Coconut source)
            return throwIO(GrpcException(  #257 (line in Coconut source)
                GrpcInternal(), Just(f"Could not decompress a message: {reason}")))  #258 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #253 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #253 (line in Coconut source)
                _coconut.match_already_handled()  #253 (line in Coconut source)
            else:  #253 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #253 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #253 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #253 (line in Coconut source)


@do  #262 (line in Coconut source)
@_coconut_lazy_annotated  #263 (line in Coconut source)
async def _told(incoming: Incoming[T.Any]) -> IO[T.Any]:  #263 (line in Coconut source)
    """What there is to know at the end, which is only told once."""  #264 (line in Coconut source)
    if (await readIORef(incoming.received)).isTold:  #265 (line in Coconut source)
        return throwIO(RecvAfterFinal())  #266 (line in Coconut source)
    await modifyIORef(incoming.received, ((lambda _coconut_obj: _coconut_obj._replace(isTold=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", isTold=True)))  #267 (line in Coconut source)
    return incoming.end  #268 (line in Coconut source)



_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def recvEither(  #271 (line in Coconut source)
    incoming: Incoming[_coconut_typevar_E_2]  #272 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_E_2, (_coconut.typing.Tuple[InboundMeta, bytes])]]:  #273 (line in Coconut source)
    """The next message, or the end."""  #274 (line in Coconut source)
    return _coconut_tail_call_of(withMVar)(incoming.lock, lambda _: _either(incoming))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvEither)  #271 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #279 (line in Coconut source)

@do  #278 (line in Coconut source)
@_coconut_lazy_annotated  #279 (line in Coconut source)
async def _either(incoming: Incoming[_coconut_typevar_E_3]) -> IO[Either[_coconut_typevar_E_3, (_coconut.typing.Tuple[InboundMeta, bytes])]]:  #279 (line in Coconut source)
    message = await _next(incoming)  #280 (line in Coconut source)
    return (  #281 (line in Coconut source)
        IO.__pure__(Right(message.x))  #282 (line in Coconut source)
        if (isinstance)(message, Just)  #283 (line in Coconut source)
        else _told(incoming).__fmap__(Left))  #284 (line in Coconut source)



_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #289 (line in Coconut source)

@do  #288 (line in Coconut source)
@_coconut_lazy_annotated  #289 (line in Coconut source)
async def _both(  #289 (line in Coconut source)
    incoming: Incoming[_coconut_typevar_E_4]  #290 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[(_coconut.typing.Tuple[InboundMeta, bytes])], Maybe[_coconut_typevar_E_4]])]:  #291 (line in Coconut source)
    message = await _next(incoming)  #292 (line in Coconut source)
    received = await readIORef(incoming.received)  #293 (line in Coconut source)
    isEnd = (isinstance)(message, Nothing) or received.isOver and received.size == 0  #294 (line in Coconut source)
    end = await (_told(incoming).__fmap__(Just) if isEnd else IO.__pure__(nothing))  #295 (line in Coconut source)
    return IO.__pure__((message, end))  #296 (line in Coconut source)



_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def recvBoth(  #299 (line in Coconut source)
    incoming: Incoming[_coconut_typevar_E_5]  #300 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Maybe[(_coconut.typing.Tuple[InboundMeta, bytes])], Maybe[_coconut_typevar_E_5]])]:  #301 (line in Coconut source)
    """The next message and the end, if it's known to be the last one."""  #302 (line in Coconut source)
    return _coconut_tail_call_of(withMVar)(incoming.lock, lambda _: _both(incoming))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvBoth)  #299 (line in Coconut source)


@do  #306 (line in Coconut source)
@_coconut_lazy_annotated  #307 (line in Coconut source)
async def skipAll(incoming: Incoming[T.Any]) -> IO[T.Any]:  #307 (line in Coconut source)
    """Reads all that's still coming, and throws it away."""  #308 (line in Coconut source)
    return withMVar(incoming.lock, lambda _: _skip(incoming))  #309 (line in Coconut source)



@do  #312 (line in Coconut source)
@_coconut_lazy_annotated  #313 (line in Coconut source)
async def _skip(incoming: Incoming[T.Any]) -> IO[T.Any]:  #313 (line in Coconut source)
    if (await readIORef(incoming.received)).isOver:  #314 (line in Coconut source)
        return incoming.end  #315 (line in Coconut source)
    await _read(incoming)  #316 (line in Coconut source)
    await modifyIORef(incoming.received, ((lambda _coconut_obj: _coconut_obj._replace(pieces=(), size=0)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", pieces=(), size=0)))  #317 (line in Coconut source)
    return _skip(incoming)  #318 (line in Coconut source)



@_coconut_tco  #321 (line in Coconut source)
def isFinished(incoming: Incoming[T.Any]) -> IO[bool]:  #321 (line in Coconut source)
    """Whether there's nothing that hasn't been read."""  #322 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(incoming.received).__fmap__)(  #323 (line in Coconut source)
        lambda received: received.isTold or received.isOver and received.size == 0)  #324 (line in Coconut source)


# Exceptions that end a call from the outside:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFinished)  #321 (line in Coconut source)


if TYPE_CHECKING:  #331 (line in Coconut source)
    Failure = _coconut.TypeAliasType("Failure", 'TVar[Maybe[BaseException]]')  # type: _coconut.typing.TypeAlias  #331 (line in Coconut source)
else:  #331 (line in Coconut source)
    Failure = _coconut_type_alias('Failure', 'TVar[Maybe[BaseException]]', _coconut.globals())  #331 (line in Coconut source)


_NO_FAILURE: Maybe[BaseException] = Nothing()  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def newFailure() -> IO[Failure]:  #336 (line in Coconut source)
    return _coconut_tail_call_of(newTVarIO)(_NO_FAILURE)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFailure)  #336 (line in Coconut source)


@do  #339 (line in Coconut source)
@_coconut_lazy_annotated  #340 (line in Coconut source)
async def failWith(failure: Failure, err: BaseException) -> STM[T.Any]:  #340 (line in Coconut source)
    before = await readTVar(failure)  #341 (line in Coconut source)
    return (  #342 (line in Coconut source)
        writeTVar(failure, Just(err))  #343 (line in Coconut source)
        if (isinstance)(before, Nothing)  #344 (line in Coconut source)
        else STM.__pure__(()))  #345 (line in Coconut source)



@do  #349 (line in Coconut source)
@_coconut_lazy_annotated  #350 (line in Coconut source)
async def unlessFailed(failure: Failure) -> STM[T.Any]:  #350 (line in Coconut source)
    """Waits until there's a failure, and throws it."""  #351 (line in Coconut source)
    err = await readTVar(failure)  #352 (line in Coconut source)
    return throwSTM(err.x) if (isinstance)(err, Just) else STM.__empty__()  #353 (line in Coconut source)



__all__ = [  #356 (line in Coconut source)
    "CallSetupUnsupportedCompression",  #357 (line in Coconut source)
    "Failure",  #358 (line in Coconut source)
    "failWith",  #359 (line in Coconut source)
    "Incoming",  #360 (line in Coconut source)
    "isFinished",  #361 (line in Coconut source)
    "newFailure",  #362 (line in Coconut source)
    "newIncoming",  #363 (line in Coconut source)
    "newOutgoing",  #364 (line in Coconut source)
    "Outgoing",  #365 (line in Coconut source)
    "ProtocolException",  #366 (line in Coconut source)
    "RecvAfterFinal",  #367 (line in Coconut source)
    "recvBoth",  #368 (line in Coconut source)
    "recvEither",  #369 (line in Coconut source)
    "SendAfterFinal",  #370 (line in Coconut source)
    "sendBytes",  #371 (line in Coconut source)
    "sendingBody",  #372 (line in Coconut source)
    "sendMessage",  #373 (line in Coconut source)
    "skipAll",  #374 (line in Coconut source)
    "stopSending",  #375 (line in Coconut source)
    "TooFewInputs",  #376 (line in Coconut source)
    "TooFewOutputs",  #377 (line in Coconut source)
    "TooManyInputs",  #378 (line in Coconut source)
    "TooManyOutputs",  #379 (line in Coconut source)
    "UnexpectedTrailersOnly",  #380 (line in Coconut source)
    "unlessFailed"]  #381 (line in Coconut source)
