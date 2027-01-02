#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6183725a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Client/Fetch.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Client.Fetch: asking a server, over HTTP or a WebSocket, or in
any other way that gets an answer's text for a request's.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Control.Monad import when  #13 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #14 (line in Coconut source)
from prelude.Data.Aeson import encode  #14 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #15 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #16 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import FetchErrorNoResult  #17 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import FetchErrorParseFailure  #17 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import GQLClientResult  #17 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import JSONResponse  #17 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import decodeResponse  #17 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import processResponse  #17 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import requestOf  #17 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import toRequest  #17 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import OPERATION_SUBSCRIPTION  #21 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import ApolloSubscription  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlComplete  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlConnectionAck  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlConnectionInit  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlData  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlError  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlPing  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlPong  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Apollo import GqlSubscribe  #22 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #33 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #33 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #33 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest  #33 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import tlsManagerSettings  #36 (line in Coconut source)
from prelude.Network.URI import URI  #37 (line in Coconut source)
from prelude.Network.URI import parseURI  #37 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #38 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #38 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #38 (line in Coconut source)
from prelude.Network.WebSockets import runClientWith  #38 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #38 (line in Coconut source)
from prelude.Wuss import runSecureClientWith  #42 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def fetch(tp: type[_coconut_typevar_A_0], send: _coconut.typing.Callable[[bytes], T.Any], args: T.Any) -> T.Any:  #45 (line in Coconut source)
    """
    fetch ::
      (Fetch a, Monad m) =>
      (ByteString -> m ByteString) -> Args a -> m (Either (FetchError a) a)
    -- asks for a type that has a @requestType, with a function that gets the
    --  answer to a request
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(decodeResponse, tp), send(encode(toRequest(tp, args))))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetch)  #45 (line in Coconut source)


class GQLClient(_coconut.NamedTuple("GQLClient", [("clientURI", 'str'), ("clientHeaders", 'T.Mapping[str, str]')])):  #56 (line in Coconut source)
    """
    data GQLClient = GQLClient {clientHeaders :: Map Text Text, clientURI :: String}
    -- with an address that starts with http, https, ws, or wss
    """  #60 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('clientURI', 'clientHeaders')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        clientURI: str  #56 (line in Coconut source)
        clientHeaders: T.Mapping[str, str]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clientURI, clientHeaders,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls, clientURI: str, clientHeaders: T.Mapping[str, str]=frozendict()):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (clientURI, clientHeaders))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #56 (line in Coconut source)
        _field_defaults = {"clientHeaders": __new__.__defaults__[0]}  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clientURI', 'clientHeaders'))  #56 (line in Coconut source)

def withHeaders(client: GQLClient, headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> GQLClient:  #63 (line in Coconut source)
    """
    withHeaders :: GQLClient -> [(Text, Text)] -> GQLClient
    """  #66 (line in Coconut source)
    return GQLClient(client.clientURI, frozendict({**client.clientHeaders, **dict(headers)}))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHeaders)  #63 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    class _coconut_data_fields_ResponseStream(_coconut.typing.Tuple['type[_coconut_typevar_A_1]', 'T.Any', 'GQLClient'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #70 (line in Coconut source)
        __match_args__ = ('type_', 'args', 'client')  #70 (line in Coconut source)
        def __new__(cls, type_: 'type[_coconut_typevar_A_1]', args: 'T.Any', client: 'GQLClient'):  #70 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def type_(self) -> 'type[_coconut_typevar_A_1]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def args(self) -> 'T.Any':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def client(self) -> 'GQLClient':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    class _coconut_data_fields_ResponseStream(_coconut.NamedTuple("ResponseStream", [("type_", 'type[_coconut_typevar_A_1]'), ("args", 'T.Any'), ("client", 'GQLClient')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #70 (line in Coconut source)
        __slots__ = ()  #70 (line in Coconut source)
class ResponseStream(_coconut_data_fields_ResponseStream[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #70 (line in Coconut source)
    """
    data ResponseStream a = ResponseStream {_req :: Request a, _uri :: URI, _headers :: Headers}
    """  #73 (line in Coconut source)


    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('type_', 'args', 'client')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        type_: type[_coconut_typevar_A_1]  #70 (line in Coconut source)
        args: T.Any  #70 (line in Coconut source)
        client: GQLClient  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (type_, args, client,) = _coconut.data_field_getters(3)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('type_', 'args', 'client'))  #70 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #76 (line in Coconut source)

def request(tp: type[_coconut_typevar_A_2], client: GQLClient, args: T.Any) -> ResponseStream[_coconut_typevar_A_2]:  #76 (line in Coconut source)
    """
    request :: ClientTypeConstraint a => GQLClient -> Args a -> ResponseStream a
    -- what can be asked with single or forEach
    """  #80 (line in Coconut source)
    return ResponseStream(tp, args, client)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #76 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def single(stream: ResponseStream[_coconut_typevar_A_3]) -> IO[GQLClientResult[_coconut_typevar_A_3]]:  #84 (line in Coconut source)
    """
    single :: ResponseStream a -> IO (GQLClientResult a)
    -- the first answer
    """  #88 (line in Coconut source)
    if _is_subscription(stream):  #90 (line in Coconut source)
        return _coconut_tail_call_of(_over_socket)(stream, _coconut_partial(_first, stream))  #90 (line in Coconut source)
    return _coconut_tail_call_of(_over_http)(stream)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #84 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def forEach(  #95 (line in Coconut source)
    func: _coconut.typing.Callable[[GQLClientResult[_coconut_typevar_A_4]], IO[T.Any]],  #96 (line in Coconut source)
    stream: ResponseStream[_coconut_typevar_A_4]  #97 (line in Coconut source)
    ) -> IO[Unit]:  #98 (line in Coconut source)
    """
    forEach :: (GQLClientResult a -> IO ()) -> ResponseStream a -> IO ()
    -- does something with each answer, until the server says that there won't
    --  be any more
    """  #103 (line in Coconut source)
    if _is_subscription(stream):  #105 (line in Coconut source)
        return _coconut_tail_call_of(_over_socket)(stream, _coconut_partial(_each, stream, func))  #105 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(_over_http(stream), func), pure(()))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forEach)  #95 (line in Coconut source)


def _is_subscription(stream: ResponseStream[T.Any]) -> bool:  #110 (line in Coconut source)
    return requestOf(stream.type_).requestType == OPERATION_SUBSCRIPTION  #111 (line in Coconut source)


# HTTP:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subscription)  #110 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #118 (line in Coconut source)

@do  #117 (line in Coconut source)
@_coconut_lazy_annotated  #118 (line in Coconut source)
async def _over_http(stream: ResponseStream[_coconut_typevar_A_5]) -> IO[GQLClientResult[_coconut_typevar_A_5]]:  #118 (line in Coconut source)
    initial = await parseRequest("POST " + stream.client.clientURI)  #119 (line in Coconut source)
    manager = await newManager(tlsManagerSettings)  #120 (line in Coconut source)
    headers = {"Content-Type": "application/json", **stream.client.clientHeaders}  #121 (line in Coconut source)
    response = await httpLbs(  #122 (line in Coconut source)
        initial._replace(  #123 (line in Coconut source)
            requestHeaders=_headers(headers),  #124 (line in Coconut source)
            requestBody=RequestBodyBS(encode(toRequest(stream.type_, stream.args)))),  #125 (line in Coconut source)
        manager)  #127 (line in Coconut source)
    return pure(decodeResponse(stream.type_, response.responseBody))  #129 (line in Coconut source)



def _headers(headers: T.Mapping[str, str]) -> _coconut.typing.Sequence[T.Any]:  #132 (line in Coconut source)
    return [  #133 (line in Coconut source)
        (mk(name.encode("latin-1")), value.encode("latin-1"))  #134 (line in Coconut source)
        for name, value in headers.items()]  #135 (line in Coconut source)


# WebSockets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #132 (line in Coconut source)


_protocol: str = "graphql-transport-ws"  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def _over_socket(stream: ResponseStream[T.Any], app: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_6]]) -> IO[_coconut_typevar_A_6]:  #145 (line in Coconut source)
    _coconut_case_match_to_0 = parseURI(stream.client.clientURI)  #146 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_match_set_name_scheme = _coconut.unmatched  #147 (line in Coconut source)
        _coconut_match_set_name_authority = _coconut.unmatched  #147 (line in Coconut source)
        _coconut_match_set_name_path = _coconut.unmatched  #147 (line in Coconut source)
        _coconut_match_set_name_query = _coconut.unmatched  #147 (line in Coconut source)
        scheme = _coconut.unmatched  #147 (line in Coconut source)
        authority = _coconut.unmatched  #147 (line in Coconut source)
        path = _coconut.unmatched  #147 (line in Coconut source)
        query = _coconut.unmatched  #147 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #147 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #147 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #147 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, URI if TYPE_CHECKING or _coconut_type(URI) is _coconut_type else _coconut_checkable(URI)):  #147 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, URI, 'URI', 5)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #147 (line in Coconut source)
                    _coconut_match_set_name_scheme = _coconut_match_temp_2[0]  #147 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[1]  #147 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2[2]  #147 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_2[3]  #147 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #147 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #147 (line in Coconut source)
                            _coconut_match_set_name_authority = _coconut_match_temp_4[0]  #147 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
    if _coconut_case_match_check_0:  #147 (line in Coconut source)
        scheme = _coconut_match_set_name_scheme  #147 (line in Coconut source)
        authority = _coconut_match_set_name_authority  #147 (line in Coconut source)
        path = _coconut_match_set_name_path  #147 (line in Coconut source)
        query = _coconut_match_set_name_query  #147 (line in Coconut source)
    if _coconut_case_match_check_0 and not (scheme in _ports):  #147 (line in Coconut source)
        _coconut_case_match_check_0 = False  #147 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            assert scheme in _ports  #147 (line in Coconut source)
        _coconut_where_run_0 = runSecureClientWith if scheme in ("wss:", "https:") else runClientWith  #157 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_run_0)(authority.uriRegName,  #148 (line in Coconut source)
            int(authority.uriPort[1:] or _ports[scheme]),  #149 (line in Coconut source)
            (path or "/") + query,  #150 (line in Coconut source)
            defaultConnectionOptions,  #151 (line in Coconut source)
            _headers(  #152 (line in Coconut source)
                {"Sec-WebSocket-Protocol": _protocol, **stream.client.clientHeaders}),  #153 (line in Coconut source)
            app)  #155 (line in Coconut source)

    return _coconut_tail_call_of(throwIO)(ValueError(f'Invalid Endpoint: "{stream.client.clientURI}"!'))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_socket)  #145 (line in Coconut source)


_ports: T.Mapping[str, int] = {"ws:": 80, "wss:": 443, "http:": 80, "https:": 443}  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


#: what the one subscription of a connection is called
_session: str = "1"  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _send(  #168 (line in Coconut source)
    connection: Connection,  #169 (line in Coconut source)
    tp: T.Any,  #170 (line in Coconut source)
    payload: Maybe[T.Any]=nothing  #171 (line in Coconut source)
    ) -> IO[Unit]:  #172 (line in Coconut source)
    return _coconut_tail_call_of(sendTextData)(  #173 (line in Coconut source)
        connection,  #174 (line in Coconut source)
        encode(ApolloSubscription(  #175 (line in Coconut source)
            Just(_session) if tp in (GqlSubscribe(), GqlComplete()) else nothing,  #176 (line in Coconut source)
            tp,  #177 (line in Coconut source)
            payload)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #168 (line in Coconut source)


@do  #183 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
async def _subscribe(stream: ResponseStream[T.Any], connection: Connection) -> IO[Unit]:  #184 (line in Coconut source)
    await _send(connection, GqlConnectionInit())  #185 (line in Coconut source)
    await _wait_for_ack(connection)  #186 (line in Coconut source)
    return _send(connection, GqlSubscribe(), Just(toRequest(stream.type_, stream.args)))  #187 (line in Coconut source)



@do  #190 (line in Coconut source)
@_coconut_lazy_annotated  #191 (line in Coconut source)
async def _wait_for_ack(connection: Connection) -> IO[Unit]:  #191 (line in Coconut source)
    message = await receiveData(bytes, connection)  #192 (line in Coconut source)
    _coconut_case_match_to_1 = eitherDecode(ApolloSubscription, message)  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_temp_6 = _coconut_sentinel  #194 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #194 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #194 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #194 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #194 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_5[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ApolloSubscription if TYPE_CHECKING or _coconut_type(ApolloSubscription) is _coconut_type else _coconut_checkable(ApolloSubscription)):  #194 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_7, ApolloSubscription, 'ApolloSubscription', 3)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #194 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6[1]  #194 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, GqlConnectionAck if TYPE_CHECKING or _coconut_type(GqlConnectionAck) is _coconut_type else _coconut_checkable(GqlConnectionAck)):  #194 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, GqlConnectionAck, 'GqlConnectionAck', 0)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #194 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #194 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #194 (line in Coconut source)
        return pure(())  #195 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #196 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #196 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #196 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_5 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #196 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #196 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10[0]  #196 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_6 is _coconut_match_temp_11 or _coconut.isinstance(_coconut_match_temp_11, ApolloSubscription if TYPE_CHECKING or _coconut_type(ApolloSubscription) is _coconut_type else _coconut_checkable(ApolloSubscription))):  #196 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, ApolloSubscription, 'ApolloSubscription', 3) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #196 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #196 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[1]  #196 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, GqlPing if TYPE_CHECKING or _coconut_type(GqlPing) is _coconut_type else _coconut_checkable(GqlPing)):  #196 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, GqlPing, 'GqlPing', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #196 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
            return (seqM)(_send(connection, GqlPong()), _wait_for_ack(connection))  #197 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        return throwIO(ConnectionError(  #199 (line in Coconut source)
            f"the server didn't accept the connection: {message.decode('utf-8', 'replace')}"))  #200 (line in Coconut source)



_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #205 (line in Coconut source)

@do  #204 (line in Coconut source)
@_coconut_lazy_annotated  #205 (line in Coconut source)
async def _next(  #205 (line in Coconut source)
    stream: ResponseStream[_coconut_typevar_A_7],  #206 (line in Coconut source)
    connection: Connection  #207 (line in Coconut source)
    ) -> IO[Maybe[GQLClientResult[_coconut_typevar_A_7]]]:  #208 (line in Coconut source)
    """The next answer, or Nothing if there aren't any more."""  #209 (line in Coconut source)
    message = await receiveData(bytes, connection)  #210 (line in Coconut source)
    wanted = T.cast(T.Any, ApolloSubscription)[T.cast(T.Any, JSONResponse)[stream.type_]]  #211 (line in Coconut source)
    _coconut_case_match_to_2 = eitherDecode(wanted, message)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_temp_16 = _coconut_match_temp_17 = _coconut_sentinel  #213 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #213 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #213 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #213 (line in Coconut source)
            _coconut_match_set_name_response = _coconut.unmatched  #213 (line in Coconut source)
            response = _coconut.unmatched  #213 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #213 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #213 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_temp_15[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ApolloSubscription if TYPE_CHECKING or _coconut_type(ApolloSubscription) is _coconut_type else _coconut_checkable(ApolloSubscription)):  #213 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_18, ApolloSubscription, 'ApolloSubscription', 3)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #213 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_16[1]  #213 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_16[2]  #213 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_19, GqlData if TYPE_CHECKING or _coconut_type(GqlData) is _coconut_type else _coconut_checkable(GqlData))) and (_coconut.isinstance(_coconut_match_temp_20, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #213 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, GqlData, 'GqlData', 0)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                            if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_17 is not None):  #213 (line in Coconut source)
                                _coconut_match_set_name_response = _coconut_match_temp_17[0]  #213 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #213 (line in Coconut source)
        if _coconut_case_match_check_2:  #213 (line in Coconut source)
            response = _coconut_match_set_name_response  #213 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #213 (line in Coconut source)
        return pure(Just(processResponse(response)))  #214 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #215 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #215 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #215 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #215 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #215 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22[0]  #215 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, ApolloSubscription if TYPE_CHECKING or _coconut_type(ApolloSubscription) is _coconut_type else _coconut_checkable(ApolloSubscription))):  #215 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, ApolloSubscription, 'ApolloSubscription', 3) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #215 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #215 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_24[1]  #215 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_25, GqlPing if TYPE_CHECKING or _coconut_type(GqlPing) is _coconut_type else _coconut_checkable(GqlPing)):  #215 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, GqlPing, 'GqlPing', 0)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                                if _coconut_match_temp_26 is not None:  #215 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #215 (line in Coconut source)
            return (seqM)(_send(connection, GqlPong()), _next(stream, connection))  #216 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #217 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #217 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #217 (line in Coconut source)
                if _coconut_match_temp_27 is not None:  #217 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27[0]  #217 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_28 or _coconut.isinstance(_coconut_match_temp_28, ApolloSubscription if TYPE_CHECKING or _coconut_type(ApolloSubscription) is _coconut_type else _coconut_checkable(ApolloSubscription))):  #217 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, ApolloSubscription, 'ApolloSubscription', 3) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #217 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #217 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[1]  #217 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, GqlComplete if TYPE_CHECKING or _coconut_type(GqlComplete) is _coconut_type else _coconut_checkable(GqlComplete)):  #217 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, GqlComplete, 'GqlComplete', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #217 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #217 (line in Coconut source)
            return pure(nothing)  #218 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #219 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #219 (line in Coconut source)
                _coconut_match_set_name_response = _coconut.unmatched  #219 (line in Coconut source)
                response = _coconut.unmatched  #219 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #219 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #219 (line in Coconut source)
                if _coconut_match_temp_32 is not None:  #219 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32[0]  #219 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_33 or _coconut.isinstance(_coconut_match_temp_33, ApolloSubscription if TYPE_CHECKING or _coconut_type(ApolloSubscription) is _coconut_type else _coconut_checkable(ApolloSubscription))):  #219 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ApolloSubscription, 'ApolloSubscription', 3) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_33 else _coconut_match_temp_33  # type: _coconut_matched_fields  #219 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #219 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_34[1]  #219 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_34[2]  #219 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_35, GqlError if TYPE_CHECKING or _coconut_type(GqlError) is _coconut_type else _coconut_checkable(GqlError))) and ((not TYPE_CHECKING and _coconut_match_temp_17 is _coconut_match_temp_36 or _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #219 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, GqlError, 'GqlError', 0)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_17 is not _coconut_match_temp_36 else _coconut_match_temp_36  # type: _coconut_matched_fields  #219 (line in Coconut source)
                                if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #219 (line in Coconut source)
                                    _coconut_match_set_name_response = _coconut_match_temp_38[0]  #219 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #219 (line in Coconut source)
            if _coconut_case_match_check_2:  #219 (line in Coconut source)
                response = _coconut_match_set_name_response  #219 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #219 (line in Coconut source)
            return pure(Just(processResponse(response)))  #220 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #221 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #221 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #221 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #221 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #221 (line in Coconut source)
            return _next(stream, connection)  #222 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #223 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #223 (line in Coconut source)
            problem = _coconut.unmatched  #223 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #223 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #223 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_40[0]  #223 (line in Coconut source)
                _coconut_case_match_check_2 = True  #223 (line in Coconut source)
        if _coconut_case_match_check_2:  #223 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #223 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #223 (line in Coconut source)
            return pure(Just(Left(FetchErrorParseFailure(problem))))  #224 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #212 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #212 (line in Coconut source)
                _coconut.match_already_handled()  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #212 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #212 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #228 (line in Coconut source)

@do  #227 (line in Coconut source)
@_coconut_lazy_annotated  #228 (line in Coconut source)
async def _first(  #228 (line in Coconut source)
    stream: ResponseStream[_coconut_typevar_A_8],  #229 (line in Coconut source)
    connection: Connection  #230 (line in Coconut source)
    ) -> IO[GQLClientResult[_coconut_typevar_A_8]]:  #231 (line in Coconut source)
    await _subscribe(stream, connection)  #232 (line in Coconut source)
    found = await _next(stream, connection)  #233 (line in Coconut source)
    await when((isinstance)(found, Just), _send(connection, GqlComplete()))  #234 (line in Coconut source)
    return pure(fromMaybe(Left(FetchErrorNoResult()), found))  #235 (line in Coconut source)



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def _each(  #238 (line in Coconut source)
    stream: ResponseStream[_coconut_typevar_A_9],  #239 (line in Coconut source)
    func: _coconut.typing.Callable[[GQLClientResult[_coconut_typevar_A_9]], IO[T.Any]],  #240 (line in Coconut source)
    connection: Connection  #241 (line in Coconut source)
    ) -> IO[Unit]:  #242 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def _coconut_where_go_0() -> IO[Unit]:  #243 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_next(stream, connection), _coconut_lambda_partial(maybe,  #244 (line in Coconut source)
            pure(()), lambda x: (seqM)(func(x), _coconut_where_go_0())))  #245 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #244 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(_subscribe(stream, connection), _coconut_where_go_0())  #243 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #238 (line in Coconut source)


__all__ = [  #249 (line in Coconut source)
    "fetch",  #250 (line in Coconut source)
    "forEach",  #251 (line in Coconut source)
    "GQLClient",  #252 (line in Coconut source)
    "request",  #253 (line in Coconut source)
    "ResponseStream",  #254 (line in Coconut source)
    "single",  #255 (line in Coconut source)
    "withHeaders"]  #256 (line in Coconut source)
