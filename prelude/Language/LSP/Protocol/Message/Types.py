#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3dcd68a8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Message/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Message.Types: messages: requests, their responses, and
notifications.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Maybe import fromMaybeNone  #9 (line in Coconut source)
from prelude.Data.Aeson import Null  #10 (line in Coconut source)
from prelude.Data.Aeson import Object  #10 (line in Coconut source)
from prelude.Data.Aeson import String  #10 (line in Coconut source)
from prelude.Data.Aeson import Value  #10 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import CustomMethod  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import Method  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import Notification  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import Request  #11 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import Structure  #17 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import encoded  #17 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import parsed  #17 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Enumerations import ErrorCodes  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Enumerations import LSPErrorCodes  #22 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    LspId = _coconut.TypeAliasType("LspId", '_coconut.typing.Union[int, str]')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    LspId = _coconut_type_alias('LspId', '_coconut.typing.Union[int, str]', _coconut.globals())  #24 (line in Coconut source)



_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_TNotificationMessage(_coconut.typing.Tuple['_coconut.typing.Union[Notification[_coconut_typevar_P_0], CustomMethod]', '_coconut_typevar_P_0', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #27 (line in Coconut source)
        __match_args__ = ('method', 'params', 'jsonrpc')  #27 (line in Coconut source)
        def __new__(cls,  #27 (line in Coconut source)
            method: '_coconut.typing.Union[Notification[_coconut_typevar_P_0], CustomMethod]',  #28 (line in Coconut source)
            params: '_coconut_typevar_P_0',  #29 (line in Coconut source)
            jsonrpc: 'str'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def method(self) -> '_coconut.typing.Union[Notification[_coconut_typevar_P_0], CustomMethod]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def params(self) -> '_coconut_typevar_P_0':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def jsonrpc(self) -> 'str':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_TNotificationMessage(_coconut.NamedTuple("TNotificationMessage", [("method", '_coconut.typing.Union[Notification[_coconut_typevar_P_0], CustomMethod]'), ("params", '_coconut_typevar_P_0'), ("jsonrpc", 'str')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class TNotificationMessage(_coconut_data_fields_TNotificationMessage[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #27 (line in Coconut source)
    """
    data TNotificationMessage (m :: Method f Notification)
    """  #34 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('method', 'params', 'jsonrpc')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        method: _coconut.typing.Union[Notification[_coconut_typevar_P_0], CustomMethod]  #27 (line in Coconut source)
        params: _coconut_typevar_P_0  #27 (line in Coconut source)
        jsonrpc: str  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, params, jsonrpc,) = _coconut.data_field_getters(3)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    def __new__(cls,  #27 (line in Coconut source)
        method: _coconut.typing.Union[Notification[_coconut_typevar_P_0], CustomMethod],  #28 (line in Coconut source)
        params: _coconut_typevar_P_0,  #29 (line in Coconut source)
        jsonrpc: str="2.0"):  #30 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (method, params, jsonrpc))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #27 (line in Coconut source)
        _field_defaults = {"jsonrpc": __new__.__defaults__[0]}  #27 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def __toJSON__(self) -> Value:  #36 (line in Coconut source)
        return _coconut_tail_call_of(Object)({  #36 (line in Coconut source)
                "jsonrpc": String(self.jsonrpc),  #38 (line in Coconut source)
                "method": String(self.method.method),  #39 (line in Coconut source)
                **_params(self.params)})  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'params', 'jsonrpc'))  #36 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_TRequestMessage(_coconut.typing.Tuple['LspId', '_coconut.typing.Union[Request[_coconut_typevar_P_1, T.Any], CustomMethod]', '_coconut_typevar_P_1', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_1]):  #45 (line in Coconut source)
        __match_args__ = ('id_', 'method', 'params', 'jsonrpc')  #45 (line in Coconut source)
        def __new__(cls,  #45 (line in Coconut source)
            id_: 'LspId',  #46 (line in Coconut source)
            method: '_coconut.typing.Union[Request[_coconut_typevar_P_1, T.Any], CustomMethod]',  #47 (line in Coconut source)
            params: '_coconut_typevar_P_1',  #48 (line in Coconut source)
            jsonrpc: 'str'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def id_(self) -> 'LspId':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def method(self) -> '_coconut.typing.Union[Request[_coconut_typevar_P_1, T.Any], CustomMethod]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def params(self) -> '_coconut_typevar_P_1':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def jsonrpc(self) -> 'str':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_TRequestMessage(_coconut.NamedTuple("TRequestMessage", [("id_", 'LspId'), ("method", '_coconut.typing.Union[Request[_coconut_typevar_P_1, T.Any], CustomMethod]'), ("params", '_coconut_typevar_P_1'), ("jsonrpc", 'str')]), _coconut.typing.Generic[_coconut_typevar_P_1]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class TRequestMessage(_coconut_data_fields_TRequestMessage[_coconut_typevar_P_1], _coconut.typing.Generic[_coconut_typevar_P_1]):  #45 (line in Coconut source)
    """
    data TRequestMessage (m :: Method f Request)
    """  #53 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('id_', 'method', 'params', 'jsonrpc')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        id_: LspId  #45 (line in Coconut source)
        method: _coconut.typing.Union[Request[_coconut_typevar_P_1, T.Any], CustomMethod]  #45 (line in Coconut source)
        params: _coconut_typevar_P_1  #45 (line in Coconut source)
        jsonrpc: str  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id_, method, params, jsonrpc,) = _coconut.data_field_getters(4)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    def __new__(cls,  #45 (line in Coconut source)
        id_: LspId,  #46 (line in Coconut source)
        method: _coconut.typing.Union[Request[_coconut_typevar_P_1, T.Any], CustomMethod],  #47 (line in Coconut source)
        params: _coconut_typevar_P_1,  #48 (line in Coconut source)
        jsonrpc: str="2.0"):  #49 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (id_, method, params, jsonrpc))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #45 (line in Coconut source)
        _field_defaults = {"jsonrpc": __new__.__defaults__[0]}  #45 (line in Coconut source)

    @_coconut_tco  #55 (line in Coconut source)
    def __toJSON__(self) -> Value:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Object)({  #55 (line in Coconut source)
                "jsonrpc": String(self.jsonrpc),  #57 (line in Coconut source)
                "id": encoded(self.id_),  #58 (line in Coconut source)
                "method": String(self.method.method),  #59 (line in Coconut source)
                **_params(self.params)})  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id_', 'method', 'params', 'jsonrpc'))  #55 (line in Coconut source)

def _params(params: T.Any) -> T.Mapping[str, Value]:  #65 (line in Coconut source)
    return _coconut_frozendict() if params is None else {"params": encoded(params)}  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #65 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_TResponseError(_coconut.typing.Tuple['_coconut.typing.Union[LSPErrorCodes, ErrorCodes, int]', 'str', 'Maybe[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0]):  #69 (line in Coconut source)
        __match_args__ = ('code', 'message', 'data')  #69 (line in Coconut source)
        def __new__(cls,  #69 (line in Coconut source)
            code: '_coconut.typing.Union[LSPErrorCodes, ErrorCodes, int]',  #70 (line in Coconut source)
            message: 'str', data: 'Maybe[_coconut_typevar_E_0]'):  #71 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def code(self) -> '_coconut.typing.Union[LSPErrorCodes, ErrorCodes, int]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def message(self) -> 'str':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def data(self) -> 'Maybe[_coconut_typevar_E_0]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_TResponseError(_coconut.NamedTuple("TResponseError", [("code", '_coconut.typing.Union[LSPErrorCodes, ErrorCodes, int]'), ("message", 'str'), ("data", 'Maybe[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_E_0]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class TResponseError(_coconut_data_fields_TResponseError[_coconut_typevar_E_0],  #69 (line in Coconut source)
    Structure, _coconut.typing.Generic[_coconut_typevar_E_0]):  #73 (line in Coconut source)
    """
    data TResponseError (m :: Method f Request)
    """  #76 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('code', 'message', 'data')  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        code: _coconut.typing.Union[LSPErrorCodes, ErrorCodes, int]  #69 (line in Coconut source)
        message: str  #69 (line in Coconut source)
        data: Maybe[_coconut_typevar_E_0]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, message, data,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #69 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #69 (line in Coconut source)
        __iter_getitem__ = None  #69 (line in Coconut source)
    def __new__(cls,  #69 (line in Coconut source)
        code: _coconut.typing.Union[LSPErrorCodes, ErrorCodes, int],  #70 (line in Coconut source)
        message: str,  #71 (line in Coconut source)
        data: Maybe[_coconut_typevar_E_0]=nothing):  #72 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (code, message, data))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #69 (line in Coconut source)
        _field_defaults = {"data": __new__.__defaults__[0]}  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'message', 'data'))  #69 (line in Coconut source)

if TYPE_CHECKING:  #79 (line in Coconut source)
    ResponseError = _coconut.TypeAliasType("ResponseError", 'TResponseError[Value]')  # type: _coconut.typing.TypeAlias  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    ResponseError = _coconut_type_alias('ResponseError', 'TResponseError[Value]', _coconut.globals())  #79 (line in Coconut source)



_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #82 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    class _coconut_data_fields_TResponseMessage(_coconut.typing.Tuple['_coconut.typing.Optional[LspId]', 'Either[TResponseError[T.Any], _coconut_typevar_R_0]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0]):  #82 (line in Coconut source)
        __match_args__ = ('id_', 'result', 'jsonrpc')  #82 (line in Coconut source)
        def __new__(cls,  #82 (line in Coconut source)
            id_: '_coconut.typing.Optional[LspId]',  #83 (line in Coconut source)
            result: 'Either[TResponseError[T.Any], _coconut_typevar_R_0]',  #84 (line in Coconut source)
            jsonrpc: 'str'):  #85 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def id_(self) -> '_coconut.typing.Optional[LspId]':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def result(self) -> 'Either[TResponseError[T.Any], _coconut_typevar_R_0]':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def jsonrpc(self) -> 'str':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    class _coconut_data_fields_TResponseMessage(_coconut.NamedTuple("TResponseMessage", [("id_", '_coconut.typing.Optional[LspId]'), ("result", 'Either[TResponseError[T.Any], _coconut_typevar_R_0]'), ("jsonrpc", 'str')]), _coconut.typing.Generic[_coconut_typevar_R_0]):  #82 (line in Coconut source)
        __slots__ = ()  #82 (line in Coconut source)
class TResponseMessage(_coconut_data_fields_TResponseMessage[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_R_0]):  #82 (line in Coconut source)
    """
    data TResponseMessage (m :: Method f Request)
    """  #89 (line in Coconut source)

    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('id_', 'result', 'jsonrpc')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        id_: _coconut.typing.Optional[LspId]  #82 (line in Coconut source)
        result: Either[TResponseError[T.Any], _coconut_typevar_R_0]  #82 (line in Coconut source)
        jsonrpc: str  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id_, result, jsonrpc,) = _coconut.data_field_getters(3)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    def __new__(cls,  #82 (line in Coconut source)
        id_: _coconut.typing.Optional[LspId],  #83 (line in Coconut source)
        result: Either[TResponseError[T.Any], _coconut_typevar_R_0],  #84 (line in Coconut source)
        jsonrpc: str="2.0"):  #85 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (id_, result, jsonrpc))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #82 (line in Coconut source)
        _field_defaults = {"jsonrpc": __new__.__defaults__[0]}  #82 (line in Coconut source)

    @_coconut_tco  #91 (line in Coconut source)
    def __toJSON__(self) -> Value:  #91 (line in Coconut source)
        return _coconut_tail_call_of(Object)({  #91 (line in Coconut source)
                "jsonrpc": String(self.jsonrpc),  #93 (line in Coconut source)
                "id": encoded(self.id_),  #94 (line in Coconut source)
                **_result(self.result)})  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id_', 'result', 'jsonrpc'))  #91 (line in Coconut source)

if TYPE_CHECKING:  #100 (line in Coconut source)
    def _result(result: Either[T.Any, T.Any]) -> T.Mapping[str, Value]:  #100 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #100 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #100 (line in Coconut source)
                pass  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(result)  #100 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #102 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #102 (line in Coconut source)
            return {"error": encoded(err)}  #102 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #103 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #103 (line in Coconut source)
            return {"result": encoded(x)}  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[T.Any, T.Any]', "return": 'T.Mapping[str, Value]'})  #100 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #102 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_1[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #102 (line in Coconut source)
                        _coconut_match_check_0 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                err = _coconut_match_set_name_err  #102 (line in Coconut source)

                return {"error": encoded(err)}  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #103 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #103 (line in Coconut source)
                        _coconut_match_check_0 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)

                return {"result": encoded(x)}  #103 (line in Coconut source)



        if not _coconut_match_check_0:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #100 (line in Coconut source)




if TYPE_CHECKING:  #106 (line in Coconut source)
    TMessage = _coconut.TypeAliasType("TMessage", '_coconut.typing.Union[TRequestMessage[T.Any], TNotificationMessage[T.Any]]')  # type: _coconut.typing.TypeAlias  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    TMessage = _coconut_type_alias('TMessage', '_coconut.typing.Union[TRequestMessage[T.Any], TNotificationMessage[T.Any]]', _coconut.globals())  #106 (line in Coconut source)



@_coconut_tco  #109 (line in Coconut source)
def parseMessage(method: Method, v: Value) -> Either[str, TMessage]:  #109 (line in Coconut source)
    """A request or notification, whose method is known."""  #110 (line in Coconut source)
    _coconut_where_items_0 = v.items if (isinstance)(v, Object) else _coconut_frozendict()  #115 (line in Coconut source)
    _coconut_where_params_0 = _coconut_where_items_0.get("params", Null())  #116 (line in Coconut source)


    return _coconut_tail_call_of(parsed(T.cast(T.Any, method.paramsType), _coconut_where_params_0)  #111 (line in Coconut source)
        .__bind__)(lambda x: _read_id(_coconut_where_items_0).__fmap__(lambda i: _message(method, i, x)))  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMessage)  #109 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _read_id(items: T.Mapping[str, Value]) -> Either[str, Maybe[LspId]]:  #119 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #120 (line in Coconut source)
    if "id" in items:  #120 (line in Coconut source)
        return _coconut_tail_call_of(parsed(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_0], items["id"]).__fmap__)(Just)  #120 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #120 (line in Coconut source)
        nothing)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_id)  #119 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    def _message(method: Method, i: Maybe[LspId], params: T.Any) -> TMessage:  #125 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Notification, _coconut.typing.cast(Notification, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #127 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_0):  #127 (line in Coconut source)
            _coconut_case_method_0 = method  #127 (line in Coconut source)
            return TNotificationMessage(_coconut_case_method_0, params)  #127 (line in Coconut source)
        if _coconut.isinstance(i, Just):  #130 (line in Coconut source)
            _coconut_case_i_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(i))[0]  #130 (line in Coconut source)
            return TRequestMessage(_coconut_case_i_0, T.cast(T.Any, method), params)  #130 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        if _coconut.is_instance(i, _coconut_case_instance_1):  #131 (line in Coconut source)
            return TNotificationMessage(T.cast(T.Any, method), params)  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_match_params('2 method, i, params', {"method": 'Method', "i": 'Maybe[LspId]', "params": 'T.Any', "return": 'TMessage'})  #125 (line in Coconut source)
    def _message(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("method" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("params" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Notification):  #127 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[0]  #127 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("params")  #127 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_4  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                method = _coconut_match_set_name_method  #127 (line in Coconut source)
                params = _coconut_match_set_name_params  #127 (line in Coconut source)

                return TNotificationMessage(  #127 (line in Coconut source)
                    method, params)  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("method" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("params" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_set_name_method = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #130 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("params")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #130 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_6  #130 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_7[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #130 (line in Coconut source)
                        _coconut_match_check_1 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                method = _coconut_match_set_name_method  #130 (line in Coconut source)
                i = _coconut_match_set_name_i  #130 (line in Coconut source)
                params = _coconut_match_set_name_params  #130 (line in Coconut source)

                return TRequestMessage(i, T.cast(T.Any, method), params)  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("method" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("params" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_set_name_method = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #131 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("params")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #131 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_9  #131 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_1 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #131 (line in Coconut source)
                        _coconut_match_check_1 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                method = _coconut_match_set_name_method  #131 (line in Coconut source)
                params = _coconut_match_set_name_params  #131 (line in Coconut source)

                return TNotificationMessage(T.cast(T.Any, method), params)  #131 (line in Coconut source)



        if not _coconut_match_check_1:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #125 (line in Coconut source)




@_coconut_tco  #134 (line in Coconut source)
def parseResponse(  #134 (line in Coconut source)
    method: _coconut.typing.Union[Request[T.Any, T.Any], CustomMethod],  #135 (line in Coconut source)
    v: Value  #136 (line in Coconut source)
    ) -> Either[str, TResponseMessage[T.Any]]:  #137 (line in Coconut source)
    """The response to a request with a method."""  #138 (line in Coconut source)
    _coconut_where_items_1 = v.items if (isinstance)(v, Object) else _coconut_frozendict()  #148 (line in Coconut source)


    return _coconut_tail_call_of(_read_result(  #139 (line in Coconut source)
        method,  #140 (line in Coconut source)
        _coconut_where_items_1.get("result"),  #141 (line in Coconut source)
        Null() if _coconut_where_items_1.get("error") is None else _coconut_where_items_1["error"]  #142 (line in Coconut source)
        ).__bind__)(  #143 (line in Coconut source)
        lambda result: _read_id(_coconut_where_items_1).__fmap__(  #144 (line in Coconut source)
            lambda i: TResponseMessage(fromMaybeNone(i), result)))  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseResponse)  #134 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _read_result(method: T.Any, result: _coconut.typing.Optional[Value], err: Value) -> Either[str, Either[T.Any, T.Any]]:  #151 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #153 (line in Coconut source)
        if result is None and _coconut.is_instance(err, _coconut_case_instance_2):  #153 (line in Coconut source)
            return Left("both error and result cannot be Nothing")  #153 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_3):  #154 (line in Coconut source)
            _coconut_case_result_0 = _coconut_sentinel  #154 (line in Coconut source)
            return parsed(method.resultType, _coconut_case_result_0).__fmap__(Right)  #154 (line in Coconut source)
        if result is None:  #155 (line in Coconut source)
            return parsed(T.cast(T.Any, TResponseError)[(Value if (__coconut_none_coalesce_0__ := method.errorData) is None else __coconut_none_coalesce_0__)], err).__fmap__(  #156 (line in Coconut source)
                Left)  #157 (line in Coconut source)
        return Left("both error and result cannot be present")  #159 (line in Coconut source)


else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('0 method, result, err', {"method": 'T.Any', "result": '_coconut.typing.Optional[Value]', "err": 'Value', "return": 'Either[str, Either[T.Any, T.Any]]'})  #151 (line in Coconut source)
    def _read_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #151 (line in Coconut source)
        if not TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_sentinel  #151 (line in Coconut source)
        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if _coconut_match_args_len == 3:  #153 (line in Coconut source)
                if _coconut_match_args[1] is None:  #153 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #153 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_12, Null, 'Null', 0)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #153 (line in Coconut source)
                            if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                _coconut_match_check_2 = True  #153 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #153 (line in Coconut source)
                            _coconut_match_check_2 = None  #153 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_12, Null, 'Null', 0, ())  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)

                return _coconut_tail_call_of(Left)("both error and result cannot be Nothing")  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("method" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_method = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[1]  #154 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #154 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_11 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null))):  #154 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Null, 'Null', 0) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_2 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #154 (line in Coconut source)
                        _coconut_match_check_2 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Null, 'Null', 0, ())  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                method = _coconut_match_set_name_method  #154 (line in Coconut source)
                result = _coconut_match_set_name_result  #154 (line in Coconut source)

                return _coconut_tail_call_of(parsed(method.resultType, result).__fmap__)(Right)  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("method" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("err" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                if _coconut_match_args[1] is None:  #155 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("err")  #155 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_15  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                method = _coconut_match_set_name_method  #155 (line in Coconut source)
                err = _coconut_match_set_name_err  #155 (line in Coconut source)

                return _coconut_tail_call_of(parsed(T.cast(T.Any, TResponseError)[((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := method.errorData) else Value if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else Value if (__coconut_none_coalesce_0__ := method.errorData) is None else __coconut_none_coalesce_0__)], err).__fmap__)(  #156 (line in Coconut source)
                    Left)  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 3:  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)

                return _coconut_tail_call_of(Left)("both error and result cannot be present")  #159 (line in Coconut source)



        if not _coconut_match_check_2:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #151 (line in Coconut source)




__all__ = [  #162 (line in Coconut source)
    "LspId",  #163 (line in Coconut source)
    "parseMessage",  #164 (line in Coconut source)
    "parseResponse",  #165 (line in Coconut source)
    "ResponseError",  #166 (line in Coconut source)
    "TMessage",  #167 (line in Coconut source)
    "TNotificationMessage",  #168 (line in Coconut source)
    "TRequestMessage",  #169 (line in Coconut source)
    "TResponseError",  #170 (line in Coconut source)
    "TResponseMessage"]  #171 (line in Coconut source)
