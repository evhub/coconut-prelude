#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3c26d55

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Message/Method.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Message.Method: what a method is: its name, who sends
it, and the types of its parameters and its result.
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
from enum import Enum  #7 (line in Coconut source)

from prelude.Data.Aeson import Value  #9 (line in Coconut source)


class Direction(Enum):  #12 (line in Coconut source)
    """
    data MessageDirection = ClientToServer | ServerToClient
    -- or Both, where Haskell has a method that's polymorphic
    """  #16 (line in Coconut source)

    ClientToServer = "clientToServer"  #18 (line in Coconut source)
    ServerToClient = "serverToClient"  #19 (line in Coconut source)
    Both = "both"  #20 (line in Coconut source)


def methodConstructor(method: str) -> str:  #23 (line in Coconut source)
    """The name of a method in this package, such as SMethod_TextDocumentHover."""  #24 (line in Coconut source)
    return "SMethod_" + "".join(  #25 (line in Coconut source)
        [part[:1].upper() + part[1:] for part in method.removeprefix("$/").split("/")])  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(methodConstructor)  #23 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Request(_coconut.typing.Tuple['str', 'Direction', 'T.Any', 'T.Any', 'T.Any', '_coconut.typing.Optional[str]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_R_0]):  #30 (line in Coconut source)
        __match_args__ = ('method', 'direction', 'paramsType', 'resultType', 'registrationOptions', 'registrationMethod', 'errorData')  #30 (line in Coconut source)
        def __new__(cls,  #30 (line in Coconut source)
            method: 'str',  #31 (line in Coconut source)
            direction: 'Direction',  #32 (line in Coconut source)
            paramsType: 'T.Any',  #33 (line in Coconut source)
            resultType: 'T.Any',  #34 (line in Coconut source)
            registrationOptions: 'T.Any',  #35 (line in Coconut source)
            registrationMethod: '_coconut.typing.Optional[str]',  #36 (line in Coconut source)
            errorData: 'T.Any') -> 'Request[_coconut.typing.Any, _coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def method(self) -> 'str':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def direction(self) -> 'Direction':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def paramsType(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def resultType(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def registrationOptions(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def registrationMethod(self) -> '_coconut.typing.Optional[str]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def errorData(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Request(_coconut.NamedTuple("Request", [("method", 'str'), ("direction", 'Direction'), ("paramsType", 'T.Any'), ("resultType", 'T.Any'), ("registrationOptions", 'T.Any'), ("registrationMethod", '_coconut.typing.Optional[str]'), ("errorData", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_R_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Request(_coconut_data_fields_Request[_coconut_typevar_P_0, _coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_R_0]):  #30 (line in Coconut source)
    """
    SMethod (m :: Method f Request)
    -- a method whose sender waits for a result, an R; its parameters are a P
    """  #42 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('method', 'direction', 'paramsType', 'resultType', 'registrationOptions', 'registrationMethod', 'errorData')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        method: str  #30 (line in Coconut source)
        direction: Direction  #30 (line in Coconut source)
        paramsType: T.Any  #30 (line in Coconut source)
        resultType: T.Any  #30 (line in Coconut source)
        registrationOptions: T.Any  #30 (line in Coconut source)
        registrationMethod: _coconut.typing.Optional[str]  #30 (line in Coconut source)
        errorData: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, direction, paramsType, resultType, registrationOptions, registrationMethod, errorData,) = _coconut.data_field_getters(7)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        method: str,  #31 (line in Coconut source)
        direction: Direction,  #32 (line in Coconut source)
        paramsType: T.Any,  #33 (line in Coconut source)
        resultType: T.Any,  #34 (line in Coconut source)
        registrationOptions: T.Any=None,  #35 (line in Coconut source)
        registrationMethod: _coconut.typing.Optional[str]=None,  #36 (line in Coconut source)
        errorData: T.Any=Value) -> 'Request[_coconut.typing.Any, _coconut.typing.Any]':  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (method, direction, paramsType, resultType, registrationOptions, registrationMethod, errorData))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2]}  #30 (line in Coconut source)
        _field_defaults = {"registrationOptions": __new__.__defaults__[0], "registrationMethod": __new__.__defaults__[1], "errorData": __new__.__defaults__[2]}  #30 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __repr__(self) -> str:  #44 (line in Coconut source)
        return _coconut_tail_call_of(methodConstructor)(self.method)  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'direction', 'paramsType', 'resultType', 'registrationOptions', 'registrationMethod', 'errorData'))  #44 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields_Notification(_coconut.typing.Tuple['str', 'Direction', 'T.Any', 'T.Any', '_coconut.typing.Optional[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_1]):  #47 (line in Coconut source)
        __match_args__ = ('method', 'direction', 'paramsType', 'registrationOptions', 'registrationMethod')  #47 (line in Coconut source)
        def __new__(cls,  #47 (line in Coconut source)
            method: 'str',  #48 (line in Coconut source)
            direction: 'Direction',  #49 (line in Coconut source)
            paramsType: 'T.Any',  #50 (line in Coconut source)
            registrationOptions: 'T.Any',  #51 (line in Coconut source)
            registrationMethod: '_coconut.typing.Optional[str]') -> 'Notification[_coconut.typing.Any]':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def method(self) -> 'str':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def direction(self) -> 'Direction':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def paramsType(self) -> 'T.Any':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def registrationOptions(self) -> 'T.Any':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def registrationMethod(self) -> '_coconut.typing.Optional[str]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_Notification(_coconut.NamedTuple("Notification", [("method", 'str'), ("direction", 'Direction'), ("paramsType", 'T.Any'), ("registrationOptions", 'T.Any'), ("registrationMethod", '_coconut.typing.Optional[str]')]), _coconut.typing.Generic[_coconut_typevar_P_1]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class Notification(_coconut_data_fields_Notification[_coconut_typevar_P_1], _coconut.typing.Generic[_coconut_typevar_P_1]):  #47 (line in Coconut source)
    """
    SMethod (m :: Method f Notification)
    """  #56 (line in Coconut source)

    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('method', 'direction', 'paramsType', 'registrationOptions', 'registrationMethod')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        method: str  #47 (line in Coconut source)
        direction: Direction  #47 (line in Coconut source)
        paramsType: T.Any  #47 (line in Coconut source)
        registrationOptions: T.Any  #47 (line in Coconut source)
        registrationMethod: _coconut.typing.Optional[str]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, direction, paramsType, registrationOptions, registrationMethod,) = _coconut.data_field_getters(5)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    def __new__(cls,  #47 (line in Coconut source)
        method: str,  #48 (line in Coconut source)
        direction: Direction,  #49 (line in Coconut source)
        paramsType: T.Any,  #50 (line in Coconut source)
        registrationOptions: T.Any=None,  #51 (line in Coconut source)
        registrationMethod: _coconut.typing.Optional[str]=None) -> 'Notification[_coconut.typing.Any]':  #52 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (method, direction, paramsType, registrationOptions, registrationMethod))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #47 (line in Coconut source)
        _field_defaults = {"registrationOptions": __new__.__defaults__[0], "registrationMethod": __new__.__defaults__[1]}  #47 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def __repr__(self) -> str:  #58 (line in Coconut source)
        return _coconut_tail_call_of(methodConstructor)(self.method)  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'direction', 'paramsType', 'registrationOptions', 'registrationMethod'))  #58 (line in Coconut source)

class CustomMethod(_coconut.NamedTuple("CustomMethod", [("method", 'str')])):  #61 (line in Coconut source)
    """
    SMethod_CustomMethod :: KnownSymbol s => Proxy s -> SMethod (Method_CustomMethod s)
    -- a method that isn't the protocol's, a request or a notification, whose
    --  parameters and result are any JSON
    """  #66 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('method',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        method: str  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    direction = Direction.Both  #68 (line in Coconut source)
    paramsType = Value  #69 (line in Coconut source)
    resultType = Value  #70 (line in Coconut source)
    registrationOptions = None  #71 (line in Coconut source)
    registrationMethod = None  #72 (line in Coconut source)
    errorData = Value  #73 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method',))  #73 (line in Coconut source)

SMethod_CustomMethod = CustomMethod  #76 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    Method = _coconut.TypeAliasType("Method", '_coconut.typing.Union[Request[T.Any, T.Any], Notification[T.Any], CustomMethod]')  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    Method = _coconut_type_alias('Method', '_coconut.typing.Union[Request[T.Any, T.Any], Notification[T.Any], CustomMethod]', _coconut.globals())  #78 (line in Coconut source)



@_coconut_tco  #81 (line in Coconut source)
def isOptionalMethod(m: Method) -> bool:  #81 (line in Coconut source)
    """
    isOptionalMethod :: SomeMethod -> Bool
    -- whether whoever gets it can ignore it
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(m.method.startswith)("$/")  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOptionalMethod)  #81 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "CustomMethod",  #90 (line in Coconut source)
    "Direction",  #91 (line in Coconut source)
    "isOptionalMethod",  #92 (line in Coconut source)
    "Method",  #93 (line in Coconut source)
    "methodConstructor",  #94 (line in Coconut source)
    "Notification",  #95 (line in Coconut source)
    "Request",  #96 (line in Coconut source)
    "SMethod_CustomMethod"]  #97 (line in Coconut source)
