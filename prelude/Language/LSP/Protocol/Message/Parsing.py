#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x355f54f2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Message/Parsing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Message.Parsing: reading the messages that servers and
clients get. A response doesn't say what it's a response to, so that has to be
looked up by its id.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Aeson import Object  #20 (line in Coconut source)
from prelude.Data.Aeson import Value  #20 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message import Methods as _Methods  #21 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import CustomMethod  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import Direction  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import Method  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Method import Request  #22 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Types import LspId  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Types import TMessage  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Types import TResponseMessage  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Types import parseMessage  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Types import parseResponse  #28 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Registration import TRegistration  #35 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Structures import Registration  #36 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import encoded  #37 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import parsed  #37 (line in Coconut source)

_METHODS: T.Mapping[str, Method] = {  #39 (line in Coconut source)
    m.method: m for m in map(_coconut_partial(getattr, _Methods), _Methods.__all__)}  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def methodNamed(name: str) -> Method:  #44 (line in Coconut source)
    """
    methodStringToSomeMethod :: String -> SomeMethod
    """  #47 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := _METHODS.get(name)) is None:  #48 (line in Coconut source)
        return _coconut_tail_call_of(CustomMethod)(name)  #48 (line in Coconut source)
    return __coconut_none_coalesce_0__  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(methodNamed)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def toSomeRegistration(r: Registration) -> Maybe[TRegistration]:  #51 (line in Coconut source)
    """
    toSomeRegistration :: Registration -> Maybe SomeRegistration
    -- with options of the method's own type. Nothing if they aren't what they should be
    """  #55 (line in Coconut source)
    _coconut_where_method_0 = methodNamed(r.method)  #67 (line in Coconut source)


    return _coconut_tail_call_of(either)(  #56 (line in Coconut source)
        const(nothing),  #57 (line in Coconut source)
        lambda options: Just(TRegistration(r.id_, _coconut_where_method_0, options)),  #58 (line in Coconut source)
        maybe(  #59 (line in Coconut source)
            Right(nothing),  #60 (line in Coconut source)
            lambda options: parsed(((__coconut_none_coalesce_1__ if  #61 (line in Coconut source)
                (__coconut_none_coalesce_1__ := T.cast(T.Any, _coconut_where_method_0).registrationOptions) else Value if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else Value if (__coconut_none_coalesce_1__ := T.cast(T.Any, _coconut_where_method_0).registrationOptions) is None else __coconut_none_coalesce_1__), options  #62 (line in Coconut source)
            ).__fmap__(Just),  #63 (line in Coconut source)
            r.registerOptions))  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSomeRegistration)  #51 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #70 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_FromServerMessage: 'FromServerMessage[_coconut.typing.Any]'  #70 (line in Coconut source)
class _coconut_union_FromServerMessage(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #70 (line in Coconut source)
    """
    data FromServerMessage' a = FromServerMess (SMethod m) (TMessage m) | FromServerRsp (a m) (TResponseMessage m)
    """  #73 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_FromServerMessage[_coconut.typing.Any]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FromServerMessage[_coconut.typing.Any]]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('FromServerMess', 'FromServerRsp')  #70 (line in Coconut source)

    if TYPE_CHECKING:  #78 (line in Coconut source)
        @_coconut_tco  #78 (line in Coconut source)
        def __toJSON__(self: _coconut.typing.Union[FromServerMess[_coconut_typevar_A_0], FromServerRsp[_coconut_typevar_A_0]]) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #78 (line in Coconut source)
                if _coconut.isinstance(self, FromServerMess) or _coconut.isinstance(self, FromServerRsp):  #78 (line in Coconut source)
                    pass  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #78 (line in Coconut source)
            if _coconut.isinstance(self, FromServerMess):  #80 (line in Coconut source)
                message = self.message  #80 (line in Coconut source)
                return encoded(message)  #80 (line in Coconut source)
            if _coconut.isinstance(self, FromServerRsp):  #81 (line in Coconut source)
                response = self.response  #81 (line in Coconut source)
                return encoded(response)  #81 (line in Coconut source)


            raise _coconut.NotImplementedError  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        @_coconut_tco  #78 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Value'}, classdict=_coconut.locals())  #78 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #78 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if not _coconut_match_check_0:  #80 (line in Coconut source)
                if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, FromServerMess):  #80 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FromServerMess and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, FromServerMess, 'FromServerMess', 2)  #80 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_1[1]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    message = _coconut_match_set_name_message  #80 (line in Coconut source)

                    return _coconut_tail_call_of(encoded)(message)  #80 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, FromServerRsp):  #81 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FromServerRsp and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, FromServerRsp, 'FromServerRsp', 2)  #81 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_response = _coconut_match_temp_3[1]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    response = _coconut_match_set_name_response  #81 (line in Coconut source)

                    return _coconut_tail_call_of(encoded)(response)  #81 (line in Coconut source)



            if _coconut_match_check_0 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FromServerMessage = _coconut.class_named(_coconut_py_str('FromServerMessage'))(_coconut_union_FromServerMessage)  #70 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    class _coconut_data_fields_FromServerMess(_coconut.typing.Tuple['Method', 'TMessage'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #74 (line in Coconut source)
        __match_args__ = ('method', 'message')  #74 (line in Coconut source)
        def __new__(cls, method: 'Method', message: 'TMessage') -> 'FromServerMess[_coconut.typing.Any]':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def method(self) -> 'Method':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def message(self) -> 'TMessage':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    class _coconut_data_fields_FromServerMess(_coconut.NamedTuple("FromServerMess", [("method", 'Method'), ("message", 'TMessage')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #74 (line in Coconut source)
        __slots__ = ()  #74 (line in Coconut source)
class FromServerMess(_coconut_union_FromServerMessage[_coconut_typevar_A_0], _coconut_data_fields_FromServerMess[_coconut_typevar_A_0], _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('method', 'message')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        method: Method  #74 (line in Coconut source)
        message: TMessage  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, message,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'message'))  #74 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields_FromServerRsp(_coconut.typing.Tuple['_coconut_typevar_A_0', 'TResponseMessage[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #75 (line in Coconut source)
        __match_args__ = ('method', 'response')  #75 (line in Coconut source)
        def __new__(cls, method: '_coconut_typevar_A_0', response: 'TResponseMessage[T.Any]'):  #75 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def method(self) -> '_coconut_typevar_A_0':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def response(self) -> 'TResponseMessage[T.Any]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields_FromServerRsp(_coconut.NamedTuple("FromServerRsp", [("method", '_coconut_typevar_A_0'), ("response", 'TResponseMessage[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class FromServerRsp(_coconut_union_FromServerMessage[_coconut_typevar_A_0], _coconut_data_fields_FromServerRsp[_coconut_typevar_A_0], _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('method', 'response')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        method: _coconut_typevar_A_0  #75 (line in Coconut source)
        response: TResponseMessage[T.Any]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, response,) = _coconut.data_field_getters(2)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'response'))  #75 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    FromServerMessage: _coconut.typing.TypeAlias = _coconut.typing.Union[FromServerMess[_coconut_typevar_A_0], FromServerRsp[_coconut_typevar_A_0]]  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_FromServerMessage.__union_variants__ = (FromServerMess, FromServerRsp)  #70 (line in Coconut source)
    _coconut_union_FromServerMessage.__union__ = _coconut_union_FromServerMessage  #70 (line in Coconut source)
    FromServerMessage = _coconut_union_FromServerMessage  #70 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_FromClientMessage: 'FromClientMessage[_coconut.typing.Any]'  #84 (line in Coconut source)
class _coconut_union_FromClientMessage(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #84 (line in Coconut source)
    """
    data FromClientMessage' a = FromClientMess (SMethod m) (TMessage m) | FromClientRsp (a m) (TResponseMessage m)
    """  #87 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_FromClientMessage[_coconut.typing.Any]], ...]]'  #84 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FromClientMessage[_coconut.typing.Any]]]'  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        _coconut_union_variants = ('FromClientMess', 'FromClientRsp')  #84 (line in Coconut source)

    if TYPE_CHECKING:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        def __toJSON__(self: _coconut.typing.Union[FromClientMess[_coconut_typevar_A_1], FromClientRsp[_coconut_typevar_A_1]]) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #92 (line in Coconut source)
                if _coconut.isinstance(self, FromClientMess) or _coconut.isinstance(self, FromClientRsp):  #92 (line in Coconut source)
                    pass  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #92 (line in Coconut source)
            if _coconut.isinstance(self, FromClientMess):  #94 (line in Coconut source)
                message = self.message  #94 (line in Coconut source)
                return encoded(message)  #94 (line in Coconut source)
            if _coconut.isinstance(self, FromClientRsp):  #95 (line in Coconut source)
                response = self.response  #95 (line in Coconut source)
                return encoded(response)  #95 (line in Coconut source)


            raise _coconut.NotImplementedError  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Value'}, classdict=_coconut.locals())  #92 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #92 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #92 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
            if not _coconut_match_check_1:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, FromClientMess):  #94 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is FromClientMess and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, FromClientMess, 'FromClientMess', 2)  #94 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_5[1]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    message = _coconut_match_set_name_message  #94 (line in Coconut source)

                    return _coconut_tail_call_of(encoded)(message)  #94 (line in Coconut source)

            if not _coconut_match_check_1:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, FromClientRsp):  #95 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is FromClientRsp and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, FromClientRsp, 'FromClientRsp', 2)  #95 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_response = _coconut_match_temp_7[1]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    response = _coconut_match_set_name_response  #95 (line in Coconut source)

                    return _coconut_tail_call_of(encoded)(response)  #95 (line in Coconut source)



            if _coconut_match_check_1 is False:  #92 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FromClientMessage = _coconut.class_named(_coconut_py_str('FromClientMessage'))(_coconut_union_FromClientMessage)  #84 (line in Coconut source)
if TYPE_CHECKING:  #88 (line in Coconut source)
    class _coconut_data_fields_FromClientMess(_coconut.typing.Tuple['Method', 'TMessage'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #88 (line in Coconut source)
        __match_args__ = ('method', 'message')  #88 (line in Coconut source)
        def __new__(cls, method: 'Method', message: 'TMessage') -> 'FromClientMess[_coconut.typing.Any]':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def method(self) -> 'Method':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def message(self) -> 'TMessage':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    class _coconut_data_fields_FromClientMess(_coconut.NamedTuple("FromClientMess", [("method", 'Method'), ("message", 'TMessage')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #88 (line in Coconut source)
        __slots__ = ()  #88 (line in Coconut source)
class FromClientMess(_coconut_union_FromClientMessage[_coconut_typevar_A_1], _coconut_data_fields_FromClientMess[_coconut_typevar_A_1], _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('method', 'message')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        method: Method  #88 (line in Coconut source)
        message: TMessage  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, message,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'message'))  #88 (line in Coconut source)
if TYPE_CHECKING:  #89 (line in Coconut source)
    class _coconut_data_fields_FromClientRsp(_coconut.typing.Tuple['_coconut_typevar_A_1', 'TResponseMessage[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #89 (line in Coconut source)
        __match_args__ = ('method', 'response')  #89 (line in Coconut source)
        def __new__(cls, method: '_coconut_typevar_A_1', response: 'TResponseMessage[T.Any]'):  #89 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def method(self) -> '_coconut_typevar_A_1':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def response(self) -> 'TResponseMessage[T.Any]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    class _coconut_data_fields_FromClientRsp(_coconut.NamedTuple("FromClientRsp", [("method", '_coconut_typevar_A_1'), ("response", 'TResponseMessage[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #89 (line in Coconut source)
        __slots__ = ()  #89 (line in Coconut source)
class FromClientRsp(_coconut_union_FromClientMessage[_coconut_typevar_A_1], _coconut_data_fields_FromClientRsp[_coconut_typevar_A_1], _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('method', 'response')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        method: _coconut_typevar_A_1  #89 (line in Coconut source)
        response: TResponseMessage[T.Any]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (method, response,) = _coconut.data_field_getters(2)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('method', 'response'))  #89 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    FromClientMessage: _coconut.typing.TypeAlias = _coconut.typing.Union[FromClientMess[_coconut_typevar_A_1], FromClientRsp[_coconut_typevar_A_1]]  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _coconut_union_FromClientMessage.__union_variants__ = (FromClientMess, FromClientRsp)  #84 (line in Coconut source)
    _coconut_union_FromClientMessage.__union__ = _coconut_union_FromClientMessage  #84 (line in Coconut source)
    FromClientMessage = _coconut_union_FromClientMessage  #84 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #98 (line in Coconut source)
if TYPE_CHECKING:  #98 (line in Coconut source)
    LookupFunc = _coconut.TypeAliasType("LookupFunc", '_coconut.typing.Callable[[LspId], Maybe[(_coconut.typing.Tuple[_coconut.Union[Request[T.Any, T.Any], CustomMethod], _coconut_typevar_A_2])]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    LookupFunc = _coconut_type_alias('LookupFunc', '_coconut.typing.Callable[[LspId], Maybe[(_coconut.typing.Tuple[_coconut.Union[Request[T.Any, T.Any], CustomMethod], _coconut_typevar_A_2])]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #98 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def parseServerMessage(  #101 (line in Coconut source)
    lookupId: LookupFunc[_coconut_typevar_A_3],  #102 (line in Coconut source)
    v: Value  #103 (line in Coconut source)
    ) -> Either[str, FromServerMessage[_coconut_typevar_A_3]]:  #104 (line in Coconut source)
    """
    parseServerMessage :: LookupFunc ClientToServer a -> Value -> Parser (FromServerMessage' a)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(Direction.ClientToServer, FromServerMess, FromServerRsp, lookupId, v)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseServerMessage)  #101 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def parseClientMessage(  #111 (line in Coconut source)
    lookupId: LookupFunc[_coconut_typevar_A_4],  #112 (line in Coconut source)
    v: Value  #113 (line in Coconut source)
    ) -> Either[str, FromClientMessage[_coconut_typevar_A_4]]:  #114 (line in Coconut source)
    """
    parseClientMessage :: LookupFunc ServerToClient a -> Value -> Parser (FromClientMessage' a)
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(Direction.ServerToClient, FromClientMess, FromClientRsp, lookupId, v)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseClientMessage)  #111 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _parse(wrong: Direction, mess: T.Any, rsp: T.Any, lookupId: LookupFunc[T.Any], v: Value) -> Either[str, T.Any]:  #121 (line in Coconut source)
        """A message, given the direction in which it can't go."""  #121 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #130 (line in Coconut source)
            _coconut_case_mess_0 = mess  #130 (line in Coconut source)
            _coconut_case_items_0 = _coconut.data_fields_tuple(_coconut.fields_of(Object)(v))[0]  #130 (line in Coconut source)
            _coconut_case_v_0 = v  #130 (line in Coconut source)
            if "method" in _coconut_case_items_0:  #130 (line in Coconut source)
                return parsed(str, _coconut_case_items_0["method"]).__bind__(  #131 (line in Coconut source)
                    lambda name: _parse_message(wrong, _coconut_case_mess_0, methodNamed(name), _coconut_case_v_0))  #132 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #134 (line in Coconut source)
            _coconut_case_items_1 = _coconut_sentinel  #134 (line in Coconut source)
            _coconut_case_rsp_0 = rsp  #134 (line in Coconut source)
            _coconut_case_v_1 = v  #134 (line in Coconut source)
            if "id" in _coconut_case_items_1:  #134 (line in Coconut source)
                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #135 (line in Coconut source)
                return parsed(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_0], _coconut_case_items_1["id"]).__bind__(  #135 (line in Coconut source)
                    lambda i: _parse_response(_coconut_case_rsp_0, lookupId(i), _coconut_case_v_1))  #136 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #138 (line in Coconut source)
            return Left("Got unexpected message without method or id")  #138 (line in Coconut source)
        return Left(f"expected a message, which is an Object, got: {v}")  #139 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 wrong, mess, rsp, lookupId, v', {"wrong": 'Direction', "mess": 'T.Any', "rsp": 'T.Any', "lookupId": 'LookupFunc[T.Any]', "v": 'Value', "return": 'Either[str, T.Any]'})  #121 (line in Coconut source)
    def _parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """A message, given the direction in which it can't go."""  #121 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_2:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("wrong" not in _coconut_match_kwargs) and ("mess" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("v" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_set_name_wrong = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_set_name_mess = _coconut_match_args[1]  #130 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("v")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #130 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_8  #130 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Object, 'Object', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_9[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_2 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #130 (line in Coconut source)
                        _coconut_match_check_2 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Object, 'Object', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                wrong = _coconut_match_set_name_wrong  #130 (line in Coconut source)
                mess = _coconut_match_set_name_mess  #130 (line in Coconut source)
                v = _coconut_match_set_name_v  #130 (line in Coconut source)
                items = _coconut_match_set_name_items  #130 (line in Coconut source)
                if "method" in items:  #130 (line in Coconut source)

                    return _coconut_tail_call_of(parsed(str, items["method"]).__bind__)(  #131 (line in Coconut source)
                        lambda name: _parse_message(wrong, mess, methodNamed(name), v))  #132 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_2 = False  #130 (line in Coconut source)

        if not _coconut_match_check_2:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("rsp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("lookupId" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("v" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rsp")  #134 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("lookupId")  #134 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("v")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #134 (line in Coconut source)
                    _coconut_match_set_name_rsp = _coconut_match_temp_10  #134 (line in Coconut source)
                    _coconut_match_set_name_lookupId = _coconut_match_temp_11  #134 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_12  #134 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Object, 'Object', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_13[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_2 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #134 (line in Coconut source)
                        _coconut_match_check_2 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Object, 'Object', 1, ())  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)
                rsp = _coconut_match_set_name_rsp  #134 (line in Coconut source)
                lookupId = _coconut_match_set_name_lookupId  #134 (line in Coconut source)
                v = _coconut_match_set_name_v  #134 (line in Coconut source)
                items = _coconut_match_set_name_items  #134 (line in Coconut source)
                if "id" in items:  #134 (line in Coconut source)

                    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #135 (line in Coconut source)
                    return _coconut_tail_call_of(parsed(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_0], items["id"]).__bind__)(  #135 (line in Coconut source)
                        lambda i: _parse_response(rsp, lookupId(i), v))  #136 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut_match_check_2 = False  #134 (line in Coconut source)

        if not _coconut_match_check_2:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 5:  #138 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[4]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #138 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Object, 'Object', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_2 = True  #138 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #138 (line in Coconut source)
                        _coconut_match_check_2 = None  #138 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Object, 'Object', 1, ())  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Got unexpected message without method or id")  #138 (line in Coconut source)

        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 4) != ("v" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("v")  #139 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_16  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_2 = True  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                v = _coconut_match_set_name_v  #139 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"expected a message, which is an Object, got: {v}")  #139 (line in Coconut source)



        if not _coconut_match_check_2:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #121 (line in Coconut source)




@_coconut_tco  #142 (line in Coconut source)
def _parse_message(  #142 (line in Coconut source)
    wrong: Direction,  #143 (line in Coconut source)
    mess: T.Any,  #144 (line in Coconut source)
    method: Method,  #145 (line in Coconut source)
    v: Value  #146 (line in Coconut source)
    ) -> Either[str, T.Any]:  #147 (line in Coconut source)
    if (method.direction is wrong):  #149 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{method.method} is a method for the other direction")  #148 (line in Coconut source)
    return _coconut_tail_call_of(parseMessage(method, v).__fmap__)(_coconut_partial(mess, method))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_message)  #142 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _parse_response(rsp: T.Any, found: Maybe[(_coconut.typing.Tuple[T.Any, T.Any])], v: Value) -> Either[str, T.Any]:  #153 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #153 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #153 (line in Coconut source)
                pass  #153 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #153 (line in Coconut source)
                _coconut.match_unhandled(found)  #153 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #153 (line in Coconut source)
                    pass  #153 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                _coconut.match_must_be_total(found)  #153 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        if _coconut.isinstance(found, Just) and _coconut.bool():  #155 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #155 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #155 (line in Coconut source)
            method = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)
            x = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)
            return parseResponse(method, v).__fmap__(_coconut_partial(rsp, x))  #155 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #156 (line in Coconut source)
            return Left(f"Failed in looking up response type of {v}")  #156 (line in Coconut source)


        raise _coconut.NotImplementedError  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('2 rsp, found, v', {"rsp": 'T.Any', "found": 'Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]', "v": 'Value', "return": 'Either[str, T.Any]'})  #153 (line in Coconut source)
    def _parse_response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_3:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("rsp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_set_name_rsp = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #155 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_18  #155 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #155 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19[0]  #155 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2):  #155 (line in Coconut source)
                            _coconut_match_set_name_method = _coconut_match_temp_20[0]  #155 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[1]  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_3 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #155 (line in Coconut source)
                        _coconut_match_check_3 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #155 (line in Coconut source)
            if _coconut_match_check_3:  #155 (line in Coconut source)
                rsp = _coconut_match_set_name_rsp  #155 (line in Coconut source)
                method = _coconut_match_set_name_method  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)
                v = _coconut_match_set_name_v  #155 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #155 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(rsp, Just((method, x)), v)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)

                return _coconut_tail_call_of(parseResponse(method, v).__fmap__)(_coconut_partial(rsp, x))  #155 (line in Coconut source)

        if not _coconut_match_check_3:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #156 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #156 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_22  #156 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_3 = True  #156 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #156 (line in Coconut source)
                        _coconut_match_check_3 = None  #156 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Nothing, 'Nothing', 0, ())  #156 (line in Coconut source)
            if _coconut_match_check_3:  #156 (line in Coconut source)
                v = _coconut_match_set_name_v  #156 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"Failed in looking up response type of {v}")  #156 (line in Coconut source)



        if not _coconut_match_check_3:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #153 (line in Coconut source)




__all__ = [  #159 (line in Coconut source)
    "FromClientMess",  #160 (line in Coconut source)
    "FromClientMessage",  #161 (line in Coconut source)
    "FromClientRsp",  #162 (line in Coconut source)
    "FromServerMess",  #163 (line in Coconut source)
    "FromServerMessage",  #164 (line in Coconut source)
    "FromServerRsp",  #165 (line in Coconut source)
    "LookupFunc",  #166 (line in Coconut source)
    "methodNamed",  #167 (line in Coconut source)
    "parseClientMessage",  #168 (line in Coconut source)
    "parseServerMessage",  #169 (line in Coconut source)
    "toSomeRegistration"]  #170 (line in Coconut source)
