#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb13c94e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Servant/API/WebSocket.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API.WebSocket (the servant-websockets package): WebSockets in an API.

    api = "echo" / WebSocket() | "counts" / WebSocketSource(int)

    def echo(conn: Connection) -> Handler[Unit] =
        liftIO(receiveData(str, conn).__bind__(sendTextData$(conn)))

    server = (echo, yieldMany(count()))

An endpoint has a Connection, or with WebSocketPending, a PendingConnection, so
that it can look at the request before it accepts it. WebSocketConduit(I, O) goes
by a conduit from the values that come in, as JSON, to those that go out, and
WebSocketSource(O) only sends. A request that doesn't ask for a WebSocket gets a
426, unless another route takes it.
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import liftIO  #20 (line in Coconut source)
from prelude.base.classes import seqM  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.Control.Concurrent.Async import race_  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #24 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #24 (line in Coconut source)
from prelude.Control.Exception import catch  #25 (line in Coconut source)
from prelude.Control.Monad import forever  #26 (line in Coconut source)
from prelude.Data.Aeson import decode  #27 (line in Coconut source)
from prelude.Data.Aeson import encode  #27 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #28 (line in Coconut source)
from prelude.Data.Conduit import fuse  #28 (line in Coconut source)
from prelude.Data.Conduit import runConduitRes  #28 (line in Coconut source)
import prelude.Data.Conduit.Combinators as _C  #29 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #30 (line in Coconut source)
from prelude.Network.Wai import Request  #31 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #31 (line in Coconut source)
from prelude.Network.Wai.Handler.WebSockets import websocketsApp  #32 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #33 (line in Coconut source)
from prelude.Network.WebSockets import ConnectionException  #33 (line in Coconut source)
from prelude.Network.WebSockets import PendingConnection  #33 (line in Coconut source)
from prelude.Network.WebSockets import acceptRequest  #33 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #33 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #33 (line in Coconut source)
from prelude.Network.WebSockets import receiveDataMessage  #33 (line in Coconut source)
from prelude.Network.WebSockets import sendClose  #33 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #33 (line in Coconut source)
from prelude.Network.WebSockets import withPingThread  #33 (line in Coconut source)
from prelude.Servant.API.Internal import Api  #45 (line in Coconut source)
from prelude.Servant.Internal import Handler  #46 (line in Coconut source)
from prelude.Servant.Internal import ServerError  #46 (line in Coconut source)
from prelude.Servant.Server.Internal import Check  #47 (line in Coconut source)
from prelude.Servant.Server.Internal import Fail  #47 (line in Coconut source)
from prelude.Servant.Server.Internal import Matched  #47 (line in Coconut source)
from prelude.Servant.Server.Internal import Respond  #47 (line in Coconut source)
from prelude.Servant.Server.Internal import runHandler  #47 (line in Coconut source)
from prelude.typevars import TypeForm  #48 (line in Coconut source)


#: upgradeRequired :: ServerError
upgradeRequired: ServerError = ServerError(426, "Upgrade Required")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _answer(  #55 (line in Coconut source)
    app: _coconut.typing.Callable[[PendingConnection], IO[T.Any]],  #56 (line in Coconut source)
    req: Request,  #57 (line in Coconut source)
    respond: Respond  #58 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #59 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #59 (line in Coconut source)
        respond(Fail(upgradeRequired)),  #60 (line in Coconut source)
        _coconut_base_compose(Matched, (respond, 0, False)),  #61 (line in Coconut source)
        websocketsApp(defaultConnectionOptions, app, req))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #55 (line in Coconut source)


class WebSocketPending(_coconut.collections.namedtuple("WebSocketPending", ()), Api[  #66 (line in Coconut source)
    T.Callable[[PendingConnection,], Handler[T.Any]], T.Any]):  #67 (line in Coconut source)
    """
    data WebSocketPending
    -- a WebSocket that the handler has to accept
    """  #72 (line in Coconut source)

    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #66 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #66 (line in Coconut source)
        __iter_getitem__ = None  #66 (line in Coconut source)

    @staticmethod  #74 (line in Coconut source)
    def __endpointChecks__() -> T.List[Check]:  #75 (line in Coconut source)
        return []  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __answer__(  #77 (line in Coconut source)
        self,  #78 (line in Coconut source)
        handler: _coconut.typing.Callable[[PendingConnection], Handler[T.Any]],  #79 (line in Coconut source)
        req: Request,  #80 (line in Coconut source)
        respond: Respond  #81 (line in Coconut source)
        ) -> IO[ResponseReceived]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_answer)(_coconut_base_compose(handler, (runHandler, 0, False)), req, respond)  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #77 (line in Coconut source)

class WebSocket(_coconut.collections.namedtuple("WebSocket", ()), Api[  #85 (line in Coconut source)
    T.Callable[[Connection,], Handler[T.Any]], T.Any]):  #86 (line in Coconut source)
    """
    data WebSocket
    -- a WebSocket, which closes when the handler is done
    """  #91 (line in Coconut source)

    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ()  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #85 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #85 (line in Coconut source)
        __iter_getitem__ = None  #85 (line in Coconut source)

    @staticmethod  #93 (line in Coconut source)
    def __endpointChecks__() -> T.List[Check]:  #94 (line in Coconut source)
        return []  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __answer__(  #96 (line in Coconut source)
        self,  #97 (line in Coconut source)
        handler: _coconut.typing.Callable[[Connection], Handler[T.Any]],  #98 (line in Coconut source)
        req: Request,  #99 (line in Coconut source)
        respond: Respond  #100 (line in Coconut source)
        ) -> IO[ResponseReceived]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_answer)(  #102 (line in Coconut source)
            lambda pending: acceptRequest(pending).__bind__(_coconut_base_compose(handler, (runHandler, 0, False))),  #103 (line in Coconut source)
            req,  #104 (line in Coconut source)
            respond)  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #102 (line in Coconut source)

_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_fields_WebSocketConduit(_coconut.typing.Tuple['TypeForm[_coconut_typevar_I_0]', 'TypeForm[_coconut_typevar_O_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #109 (line in Coconut source)
        __match_args__ = ('inType', 'outType')  #109 (line in Coconut source)
        def __new__(cls, inType: 'TypeForm[_coconut_typevar_I_0]', outType: 'TypeForm[_coconut_typevar_O_0]'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def inType(self) -> 'TypeForm[_coconut_typevar_I_0]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def outType(self) -> 'TypeForm[_coconut_typevar_O_0]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields_WebSocketConduit(_coconut.NamedTuple("WebSocketConduit", [("inType", 'TypeForm[_coconut_typevar_I_0]'), ("outType", 'TypeForm[_coconut_typevar_O_0]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
class WebSocketConduit(_coconut_data_fields_WebSocketConduit[_coconut_typevar_I_0, _coconut_typevar_O_0], Api[  #109 (line in Coconut source)
    ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, T.Any], T.Any], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #110 (line in Coconut source)
    """
    data WebSocketConduit i o
    -- a conduit from the values that come in to those that go out. What isn't
    --  an i is ignored.
    """  #116 (line in Coconut source)

    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('inType', 'outType')  #109 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        inType: TypeForm[_coconut_typevar_I_0]  #109 (line in Coconut source)
        outType: TypeForm[_coconut_typevar_O_0]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inType, outType,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #109 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #109 (line in Coconut source)
        __iter_getitem__ = None  #109 (line in Coconut source)

    @staticmethod  #118 (line in Coconut source)
    def __endpointChecks__() -> T.List[Check]:  #119 (line in Coconut source)
        return []  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __answer__(  #121 (line in Coconut source)
        self,  #122 (line in Coconut source)
        handler: ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, T.Any],  #123 (line in Coconut source)
        req: Request,  #124 (line in Coconut source)
        respond: Respond  #125 (line in Coconut source)
        ) -> IO[ResponseReceived]:  #126 (line in Coconut source)
        return _coconut_tail_call_of(_answer)(  #126 (line in Coconut source)
            lambda pending: acceptRequest(pending).__bind__(  #127 (line in Coconut source)
                lambda conn: _ending(newEmptyMVar.__bind__(_coconut_partial(_through, self.inType, handler, conn)))),  #128 (line in Coconut source)
            req,  #130 (line in Coconut source)
            respond)  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inType', 'outType'))  #121 (line in Coconut source)

_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #135 (line in Coconut source)
if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_WebSocketSource(_coconut.typing.Tuple['TypeForm[_coconut_typevar_O_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_1]):  #135 (line in Coconut source)
        __match_args__ = ('outType',)  #135 (line in Coconut source)
        def __new__(cls, outType: 'TypeForm[_coconut_typevar_O_1]'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def outType(self) -> 'TypeForm[_coconut_typevar_O_1]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    class _coconut_data_fields_WebSocketSource(_coconut.NamedTuple("WebSocketSource", [("outType", 'TypeForm[_coconut_typevar_O_1]')]), _coconut.typing.Generic[_coconut_typevar_O_1]):  #135 (line in Coconut source)
        __slots__ = ()  #135 (line in Coconut source)
class WebSocketSource(_coconut_data_fields_WebSocketSource[_coconut_typevar_O_1], Api[ConduitT[T.Any, _coconut_typevar_O_1, T.Any], T.Any], _coconut.typing.Generic[_coconut_typevar_O_1]):  #135 (line in Coconut source)
    """
    data WebSocketSource o
    -- the values that a conduit gives
    """  #139 (line in Coconut source)

    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('outType',)  #135 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        outType: TypeForm[_coconut_typevar_O_1]  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outType,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #135 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #135 (line in Coconut source)
        __iter_getitem__ = None  #135 (line in Coconut source)

    @staticmethod  #141 (line in Coconut source)
    def __endpointChecks__() -> T.List[Check]:  #142 (line in Coconut source)
        return []  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __answer__(  #144 (line in Coconut source)
        self,  #145 (line in Coconut source)
        handler: ConduitT[T.Any, _coconut_typevar_O_1, T.Any],  #146 (line in Coconut source)
        req: Request,  #147 (line in Coconut source)
        respond: Respond  #148 (line in Coconut source)
        ) -> IO[ResponseReceived]:  #149 (line in Coconut source)
        return _coconut_tail_call_of(_answer)(  #149 (line in Coconut source)
            lambda pending: acceptRequest(pending).__bind__(lambda conn: _ending(race_(  #150 (line in Coconut source)
                forever(receiveDataMessage(conn)),  #151 (line in Coconut source)
                runConduitWebSocket(conn, handler)))),  #152 (line in Coconut source)
            req,  #154 (line in Coconut source)
            respond)  #155 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outType',))  #144 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def _ending(action: IO[T.Any]) -> IO[Unit]:  #159 (line in Coconut source)
    """An action that's over once the connection is."""  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _coconut_where__closed_0(_exc: ConnectionException) -> IO[Unit]:  #161 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #162 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__closed_0, None, lambda: {"ConnectionException": lambda: ConnectionException, "IO": lambda: IO, "Unit": lambda: Unit})  #162 (line in Coconut source)


    return _coconut_tail_call_of(catch)(action.__fmap__(const(())), _coconut_where__closed_0)  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #159 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _through(  #165 (line in Coconut source)
    tp: T.Any,  #166 (line in Coconut source)
    conduit: ConduitT[T.Any, T.Any, T.Any],  #167 (line in Coconut source)
    conn: Connection,  #168 (line in Coconut source)
    arrived: MVar[bytes]  #169 (line in Coconut source)
    ) -> IO[Unit]:  #170 (line in Coconut source)
    """Gives a conduit what arrives, one at a time, and sends what it gives."""  #171 (line in Coconut source)
    return _coconut_tail_call_of(race_)(  #172 (line in Coconut source)
        forever(receiveData(bytes, conn).__bind__(_coconut_partial(putMVar, arrived))),  #173 (line in Coconut source)
        runConduitWebSocket(  #174 (line in Coconut source)
            conn,  #175 (line in Coconut source)
            fuse(  #176 (line in Coconut source)
                fuse(  #177 (line in Coconut source)
                    _C.repeatM(liftIO(takeMVar(arrived))),  #178 (line in Coconut source)
                    _C.concatMap(lambda text: catMaybes([decode(tp, text),]))),  #179 (line in Coconut source)
                conduit)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #165 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def runConduitWebSocket(  #187 (line in Coconut source)
    conn: Connection,  #188 (line in Coconut source)
    conduit: ConduitT[T.Any, T.Any, T.Any]  #189 (line in Coconut source)
    ) -> IO[Unit]:  #190 (line in Coconut source)
    """
    runConduitWebSocket :: Connection -> ConduitT () o (ResourceT IO) () -> IO ()
    -- sends what a conduit gives, as JSON, then closes the connection, and waits
    --  for the other side to do so too
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(withPingThread)(  #196 (line in Coconut source)
        conn,  #197 (line in Coconut source)
        10,  #198 (line in Coconut source)
        IO.__pure__(()),  #199 (line in Coconut source)
        (seqM)((seqM)(  #202 (line in Coconut source)
        runConduitRes(  #200 (line in Coconut source)
            fuse(conduit, _C.mapM_(lambda x: liftIO(sendTextData(conn, encode(x)))))),  #201 (line in Coconut source)
        sendClose(conn, "Out of data")), forever(receiveDataMessage(conn))))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduitWebSocket)  #187 (line in Coconut source)


__all__ = [  #206 (line in Coconut source)
    "runConduitWebSocket",  #207 (line in Coconut source)
    "upgradeRequired",  #208 (line in Coconut source)
    "WebSocket",  #209 (line in Coconut source)
    "WebSocketConduit",  #210 (line in Coconut source)
    "WebSocketPending",  #211 (line in Coconut source)
    "WebSocketSource"]  #212 (line in Coconut source)
