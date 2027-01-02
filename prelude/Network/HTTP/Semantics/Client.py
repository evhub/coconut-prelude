#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x501b1a74

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP/Semantics/Client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Semantics.Client (the http-semantics package): a client's
requests and responses.

    requestNoBody(methodGet, b"/", [(hAccept, b"text/plain")])
    requestBuilder(methodPost, b"/", [], byteString(b"hello"))

    def body(write, flush) = write(byteString(b"one")) `seqM` flush `seqM` write(byteString(b"two"))
    requestStreaming(methodPost, b"/", [], body)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Control.Exception import throwIO  #17 (line in Coconut source)
from prelude.Control.Exception import try_  #17 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #18 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #19 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #21 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Status import getStatus  #23 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import AnyNextTrailersMaker  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Authority  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import ByteCount  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import FileOffset  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import FileSpec  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import InpObj  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import NextTrailersMaker  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBody  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyBuilder  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyFile  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyIface  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyNone  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyStreaming  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyStreamingIface  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutObj  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Path  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Scheme  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamCancelled  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamOutOfScope  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamPushedFinal  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamTerminated  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Trailers  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import TrailersMaker  #24 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import defaultTrailersMaker  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import RequestHeaders  #50 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import Method  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #52 (line in Coconut source)


class Request(_coconut.NamedTuple("Request", [("outObj", 'OutObj')])):  #55 (line in Coconut source)
    """
    newtype Request
    """  #58 (line in Coconut source)


    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('outObj',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        outObj: OutObj  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outObj,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outObj',))  #55 (line in Coconut source)

class Response(_coconut.NamedTuple("Response", [("inpObj", 'InpObj')])):  #61 (line in Coconut source)
    """
    newtype Response
    """  #64 (line in Coconut source)


    #: type SendRequest = forall r. Request -> (Response -> IO r) -> IO r
    #: -- the function is called once the response's head is here, and what it
    #: --  doesn't read of the body isn't received
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('inpObj',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        inpObj: InpObj  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inpObj,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inpObj',))  #61 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    SendRequest = _coconut.TypeAliasType("SendRequest", '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[T.Any]]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    SendRequest = _coconut_type_alias('SendRequest', '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[T.Any]]], IO[T.Any]]', _coconut.globals())  #70 (line in Coconut source)



class Aux(_coconut.NamedTuple("Aux", [("auxPossibleClientStreams", 'IO[int]'), ("auxSendPing", 'IO[Unit]'), ("auxGoingAway", 'STM[T.Any]'), ("auxIsDrained", 'STM[T.Any]')])):  #73 (line in Coconut source)
    """
    data Aux = Aux {
        auxPossibleClientStreams :: IO Int,     -- how many more requests can be made at once
        auxSendPing :: IO (),
        auxGoingAway :: STM (),
            -- (not Haskell's) retries until the server has said that it's
            --  going away, or the connection is over, so that requests have
            --  to go elsewhere
        auxIsDrained :: STM ()      -- (not Haskell's) and until none is left
    }
    """  #89 (line in Coconut source)


    #: defaultAux :: Aux
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('auxPossibleClientStreams', 'auxSendPing', 'auxGoingAway', 'auxIsDrained')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        auxPossibleClientStreams: IO[int]  #73 (line in Coconut source)
        auxSendPing: IO[Unit]  #73 (line in Coconut source)
        auxGoingAway: STM[T.Any]  #73 (line in Coconut source)
        auxIsDrained: STM[T.Any]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (auxPossibleClientStreams, auxSendPing, auxGoingAway, auxIsDrained,) = _coconut.data_field_getters(4)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    def __new__(cls,  #73 (line in Coconut source)
        auxPossibleClientStreams: IO[int],  #74 (line in Coconut source)
        auxSendPing: IO[Unit],  #75 (line in Coconut source)
        auxGoingAway: STM[T.Any]=STM.__empty__(),  #76 (line in Coconut source)
        auxIsDrained: STM[T.Any]=STM.__pure__(())):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (auxPossibleClientStreams, auxSendPing, auxGoingAway, auxIsDrained))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #73 (line in Coconut source)
        _field_defaults = {"auxGoingAway": __new__.__defaults__[0], "auxIsDrained": __new__.__defaults__[1]}  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('auxPossibleClientStreams', 'auxSendPing', 'auxGoingAway', 'auxIsDrained'))  #73 (line in Coconut source)

defaultAux: Aux = Aux(IO.__pure__(0), IO.__pure__(()))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: type Client a = SendRequest -> Aux -> IO a
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #96 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    Client = _coconut.TypeAliasType("Client", '_coconut.typing.Callable[[SendRequest, Aux], IO[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    Client = _coconut_type_alias('Client', '_coconut.typing.Callable[[SendRequest, Aux], IO[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #96 (line in Coconut source)



class RequestGivenUp(Exception):  #99 (line in Coconut source)
    """
    data RequestGivenUp = RequestGivenUp
    -- an exception: outObjGiveUp didn't retry any more
    """  #103 (line in Coconut source)


def _request(  #106 (line in Coconut source)
    method: Method,  #107 (line in Coconut source)
    path: Path,  #108 (line in Coconut source)
    headers: RequestHeaders,  #109 (line in Coconut source)
    body: OutBody) -> Request:  #110 (line in Coconut source)
    return (Request(OutObj([(mk(b":method"), method), (mk(b":path"), path), *headers], body)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #106 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def requestNoBody(method: Method, path: Path, headers: RequestHeaders) -> Request:  #116 (line in Coconut source)
    """
    requestNoBody :: Method -> Path -> RequestHeaders -> Request
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(_request)(method, path, headers, OutBodyNone())  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestNoBody)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def requestFile(  #123 (line in Coconut source)
    method: Method,  #124 (line in Coconut source)
    path: Path,  #125 (line in Coconut source)
    headers: RequestHeaders,  #126 (line in Coconut source)
    spec: FileSpec  #127 (line in Coconut source)
    ) -> Request:  #128 (line in Coconut source)
    """
    requestFile :: Method -> Path -> RequestHeaders -> FileSpec -> Request
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_request)(method, path, headers, OutBodyFile(spec))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestFile)  #123 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def requestBuilder(  #135 (line in Coconut source)
    method: Method,  #136 (line in Coconut source)
    path: Path,  #137 (line in Coconut source)
    headers: RequestHeaders,  #138 (line in Coconut source)
    builder: Builder  #139 (line in Coconut source)
    ) -> Request:  #140 (line in Coconut source)
    """
    requestBuilder :: Method -> Path -> RequestHeaders -> Builder -> Request
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_request)(method, path, headers, OutBodyBuilder(builder))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestBuilder)  #135 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def requestStreaming(  #147 (line in Coconut source)
    method: Method,  #148 (line in Coconut source)
    path: Path,  #149 (line in Coconut source)
    headers: RequestHeaders,  #150 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[Builder], IO[Unit]], IO[Unit]], IO[T.Any]]  #151 (line in Coconut source)
    ) -> Request:  #152 (line in Coconut source)
    """
    requestStreaming :: Method -> Path -> RequestHeaders -> ((Builder -> IO ()) -> IO () -> IO ()) -> Request
    -- the body is given an action that adds to it, and one that sends what was added
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_request)(method, path, headers, OutBodyStreaming(body))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestStreaming)  #147 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def requestStreamingUnmask(  #160 (line in Coconut source)
    method: Method,  #161 (line in Coconut source)
    path: Path,  #162 (line in Coconut source)
    headers: RequestHeaders,  #163 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO], _coconut.typing.Callable[[Builder], IO[Unit]], IO[Unit]], IO[T.Any]]  #164 (line in Coconut source)
    ) -> Request:  #165 (line in Coconut source)
    """
    requestStreamingUnmask
        :: Method -> Path -> RequestHeaders
        -> ((forall x. IO x -> IO x) -> (Builder -> IO ()) -> IO () -> IO ())
        -> Request
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(requestStreamingIface)(  #172 (line in Coconut source)
        method,  #173 (line in Coconut source)
        path,  #174 (line in Coconut source)
        headers,  #175 (line in Coconut source)
        lambda iface: body(iface.outBodyUnmask, iface.outBodyPush, iface.outBodyFlush))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestStreamingUnmask)  #160 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def requestStreamingIface(  #180 (line in Coconut source)
    method: Method,  #181 (line in Coconut source)
    path: Path,  #182 (line in Coconut source)
    headers: RequestHeaders,  #183 (line in Coconut source)
    body: _coconut.typing.Callable[[OutBodyIface], IO[T.Any]]  #184 (line in Coconut source)
    ) -> Request:  #185 (line in Coconut source)
    """
    requestStreamingIface :: Method -> Path -> RequestHeaders -> (OutBodyIface -> IO ()) -> Request
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_request)(method, path, headers, OutBodyStreamingIface(body))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestStreamingIface)  #180 (line in Coconut source)


def setRequestTrailersMaker(req: Request, maker: TrailersMaker) -> Request:  #192 (line in Coconut source)
    """
    setRequestTrailersMaker :: Request -> TrailersMaker -> Request
    """  #195 (line in Coconut source)
    return Request(req.outObj._replace(outObjTrailers=maker))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestTrailersMaker)  #192 (line in Coconut source)


def setRequestGiveUp(req: Request, giveUp: STM[T.Any]) -> Request:  #199 (line in Coconut source)
    """
    setRequestGiveUp :: Request -> STM () -> Request
    """  #202 (line in Coconut source)
    return Request(req.outObj._replace(outObjGiveUp=giveUp))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestGiveUp)  #199 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #207 (line in Coconut source)

@do  #206 (line in Coconut source)
@_coconut_lazy_annotated  #207 (line in Coconut source)
async def sendRequestWith(  #207 (line in Coconut source)
    send: SendRequest,  #208 (line in Coconut source)
    req: Request,  #209 (line in Coconut source)
    handler: _coconut.typing.Callable[[Response], IO[_coconut_typevar_A_1]],  #210 (line in Coconut source)
    giveUp: STM[_coconut_typevar_G_0]  #211 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_G_0, _coconut_typevar_A_1]]:  #212 (line in Coconut source)
    """
    sendRequestWith :: SendRequest -> Request -> (Response -> IO r) -> STM g -> IO (Either g r)
    -- until the response has been dealt with, or the STM doesn't retry
    """  #216 (line in Coconut source)
    result = await try_(send(setRequestGiveUp(req, giveUp), handler), RequestGivenUp)  #217 (line in Coconut source)
    _coconut_case_match_to_0 = result  #218 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #219 (line in Coconut source)
    if TYPE_CHECKING:  #219 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #219 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #219 (line in Coconut source)
        x = _coconut.unmatched  #219 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #219 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #219 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #219 (line in Coconut source)
            _coconut_case_match_check_0 = True  #219 (line in Coconut source)
    if _coconut_case_match_check_0:  #219 (line in Coconut source)
        x = _coconut_match_set_name_x  #219 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #219 (line in Coconut source)
        return IO.__pure__(Right(x))  #220 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #221 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #221 (line in Coconut source)
            err = _coconut.unmatched  #221 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #221 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #221 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #221 (line in Coconut source)
                _coconut_case_match_check_0 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_0:  #221 (line in Coconut source)
            err = _coconut_match_set_name_err  #221 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #221 (line in Coconut source)
            why = await atomically((orElse)(giveUp.__fmap__(Left), STM.__pure__(None)))  #222 (line in Coconut source)
            return throwIO(err) if why is None else IO.__pure__(why)  #223 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #218 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #218 (line in Coconut source)
                _coconut.match_already_handled()  #218 (line in Coconut source)
            else:  #218 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #218 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #218 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def responseStatus(res: Response) -> Maybe[Status]:  #226 (line in Coconut source)
    """
    responseStatus :: Response -> Maybe Status
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(getStatus)(res.inpObj.inpObjHeaders)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStatus)  #226 (line in Coconut source)


def responseHeaders(res: Response) -> TokenHeaderTable:  #233 (line in Coconut source)
    """
    responseHeaders :: Response -> TokenHeaderTable
    """  #236 (line in Coconut source)
    return res.inpObj.inpObjHeaders  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseHeaders)  #233 (line in Coconut source)


def responseBodySize(res: Response) -> Maybe[int]:  #240 (line in Coconut source)
    """
    responseBodySize :: Response -> Maybe Int
    -- what content-length says
    """  #244 (line in Coconut source)
    return res.inpObj.inpObjBodySize  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseBodySize)  #240 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def getResponseBodyChunk(res: Response) -> IO[bytes]:  #248 (line in Coconut source)
    """
    getResponseBodyChunk :: Response -> IO ByteString
    -- b"" at the end
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(res.inpObj.inpObjBody.__fmap__)(_coconut.operator.itemgetter((0)))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseBodyChunk)  #248 (line in Coconut source)


def getResponseBodyChunk_(res: Response) -> IO[(_coconut.typing.Tuple[bytes, bool])]:  #256 (line in Coconut source)
    """
    getResponseBodyChunk' :: Response -> IO (ByteString, Bool)
    -- with whether it's the last
    """  #260 (line in Coconut source)
    return res.inpObj.inpObjBody  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseBodyChunk_)  #256 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def getResponseTrailers(res: Response) -> IO[Maybe[TokenHeaderTable]]:  #264 (line in Coconut source)
    """
    getResponseTrailers :: Response -> IO (Maybe TokenHeaderTable)
    -- once the body has been read
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(readIORef)(res.inpObj.inpObjTrailers)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseTrailers)  #264 (line in Coconut source)


__all__ = [  #272 (line in Coconut source)
    "AnyNextTrailersMaker",  #273 (line in Coconut source)
    "Authority",  #274 (line in Coconut source)
    "Aux",  #275 (line in Coconut source)
    "ByteCount",  #276 (line in Coconut source)
    "Client",  #277 (line in Coconut source)
    "defaultAux",  #278 (line in Coconut source)
    "defaultTrailersMaker",  #279 (line in Coconut source)
    "FileOffset",  #280 (line in Coconut source)
    "FileSpec",  #281 (line in Coconut source)
    "getResponseBodyChunk",  #282 (line in Coconut source)
    "getResponseBodyChunk_",  #283 (line in Coconut source)
    "getResponseTrailers",  #284 (line in Coconut source)
    "Method",  #285 (line in Coconut source)
    "NextTrailersMaker",  #286 (line in Coconut source)
    "OutBodyIface",  #287 (line in Coconut source)
    "Path",  #288 (line in Coconut source)
    "Request",  #289 (line in Coconut source)
    "requestBuilder",  #290 (line in Coconut source)
    "requestFile",  #291 (line in Coconut source)
    "RequestGivenUp",  #292 (line in Coconut source)
    "requestNoBody",  #293 (line in Coconut source)
    "requestStreaming",  #294 (line in Coconut source)
    "requestStreamingIface",  #295 (line in Coconut source)
    "requestStreamingUnmask",  #296 (line in Coconut source)
    "Response",  #297 (line in Coconut source)
    "responseBodySize",  #298 (line in Coconut source)
    "responseHeaders",  #299 (line in Coconut source)
    "responseStatus",  #300 (line in Coconut source)
    "Scheme",  #301 (line in Coconut source)
    "SendRequest",  #302 (line in Coconut source)
    "sendRequestWith",  #303 (line in Coconut source)
    "setRequestGiveUp",  #304 (line in Coconut source)
    "setRequestTrailersMaker",  #305 (line in Coconut source)
    "StreamCancelled",  #306 (line in Coconut source)
    "StreamOutOfScope",  #307 (line in Coconut source)
    "StreamPushedFinal",  #308 (line in Coconut source)
    "StreamTerminated",  #309 (line in Coconut source)
    "Trailers",  #310 (line in Coconut source)
    "TrailersMaker"]  #311 (line in Coconut source)
