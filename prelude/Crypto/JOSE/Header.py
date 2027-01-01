#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3cb0f21

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Crypto/JOSE/Header.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.JOSE.Header (the jose package): the parts of a header, each of which
either is protected, so that it can't be changed without the key, or isn't.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
import prelude.Data.Aeson as _A  #9 (line in Coconut source)


class _coconut_union_Protection(_coconut.union_base):  #12 (line in Coconut source)
    """
    data OptionalProtection = Protected | Unprotected
    data RequiredProtection = RequiredProtection
    -- the last is for signatures with one header, where everything is protected
    """  #17 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Protected], _coconut.typing.Type[Unprotected], _coconut.typing.Type[RequiredProtection]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Protection]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('Protected', 'Unprotected', 'RequiredProtection')  #12 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Protection = _coconut.class_named(_coconut_py_str('Protection'))(_coconut_union_Protection)  #12 (line in Coconut source)
class Protected(_coconut_union_Protection, _coconut.collections.namedtuple("Protected", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class Unprotected(_coconut_union_Protection, _coconut.collections.namedtuple("Unprotected", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class RequiredProtection(_coconut_union_Protection, _coconut.collections.namedtuple("RequiredProtection", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)



if TYPE_CHECKING:  #12 (line in Coconut source)
    Protection: _coconut.typing.TypeAlias = Protected | Unprotected | RequiredProtection  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_Protection.__union_variants__ = (Protected, Unprotected, RequiredProtection)  #12 (line in Coconut source)
    _coconut_union_Protection.__union__ = _coconut_union_Protection  #12 (line in Coconut source)
    Protection = _coconut_union_Protection  #12 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_HeaderParam(_coconut.typing.Tuple['Protection', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('protection', 'param')  #23 (line in Coconut source)
        def __new__(cls, protection: 'Protection', param: '_coconut_typevar_A_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def protection(self) -> 'Protection':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def param(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_HeaderParam(_coconut.NamedTuple("HeaderParam", [("protection", 'Protection'), ("param", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class HeaderParam(_coconut_data_fields_HeaderParam[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data HeaderParam p a = HeaderParam p a
    """  #26 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('protection', 'param')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        protection: Protection  #23 (line in Coconut source)
        param: _coconut_typevar_A_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (protection, param,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> HeaderParam[_coconut_typevar_B_0]:  #28 (line in Coconut source)
        return HeaderParam(self.protection, func(self.param))  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('protection', 'param'))  #29 (line in Coconut source)

def isProtected(param: HeaderParam) -> bool:  #32 (line in Coconut source)
    """isProtected :: ProtectionSupport p => Getter (HeaderParam p a) Bool"""  #33 (line in Coconut source)
    return param.protection != Unprotected()  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProtected)  #32 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

def newHeaderParamProtected(x: _coconut_typevar_A_1) -> HeaderParam[_coconut_typevar_A_1]:  #37 (line in Coconut source)
    """newHeaderParamProtected :: a -> HeaderParam OptionalProtection a"""  #38 (line in Coconut source)
    return HeaderParam(Protected(), x)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newHeaderParamProtected)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)

def newHeaderParamUnprotected(x: _coconut_typevar_A_2) -> HeaderParam[_coconut_typevar_A_2]:  #42 (line in Coconut source)
    """newHeaderParamUnprotected :: a -> HeaderParam OptionalProtection a"""  #43 (line in Coconut source)
    return HeaderParam(Unprotected(), x)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newHeaderParamUnprotected)  #42 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    _Object = _coconut.TypeAliasType("_Object", 'T.Mapping[str, _A.Value]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _Object = _coconut_type_alias('_Object', 'T.Mapping[str, _A.Value]', _coconut.globals())  #47 (line in Coconut source)



class Headers(_coconut.NamedTuple("Headers", [("protected", '_Object'), ("unprotected", '_Object'), ("support", 'Protection')])):  #50 (line in Coconut source)
    """
    What's parsed into a header: its two parts, and what its parameters'
    protection is if they're in the first. Nothing can be in the second if
    that's RequiredProtection.
    """  #55 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('protected', 'unprotected', 'support')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        protected: _Object  #50 (line in Coconut source)
        unprotected: _Object  #50 (line in Coconut source)
        support: Protection  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (protected, unprotected, support,) = _coconut.data_field_getters(3)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('protected', 'unprotected', 'support'))  #50 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def headerOptional(  #58 (line in Coconut source)
    parser: _coconut.typing.Callable[[_A.Value], Either[str, _coconut_typevar_A_3]],  #59 (line in Coconut source)
    name: str,  #60 (line in Coconut source)
    headers: Headers  #61 (line in Coconut source)
    ) -> Either[str, Maybe[HeaderParam[_coconut_typevar_A_3]]]:  #62 (line in Coconut source)
    """
    headerOptional' :: ProtectionSupport p => (Value -> Parser a) -> Text -> Maybe Object -> Maybe Object -> Parser (Maybe (HeaderParam p a))
    """  #65 (line in Coconut source)
    _coconut_case_match_to_0 = (name in headers.protected, name in headers.unprotected)  #66 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #67 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #67 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #67 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is True):  #67 (line in Coconut source)
            _coconut_case_match_check_0 = True  #67 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #67 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f'duplicate header "{name}"')  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #69 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is False):  #69 (line in Coconut source)
                _coconut_case_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #69 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
            return _coconut_tail_call_of(parser(headers.protected[name]).__fmap__)(  #70 (line in Coconut source)
                lambda x: Just(HeaderParam(headers.support, x)))  #71 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #73 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is True):  #73 (line in Coconut source)
                _coconut_case_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_case_match_check_0 and not (headers.support == RequiredProtection()):  #73 (line in Coconut source)
                _coconut_case_match_check_0 = False  #73 (line in Coconut source)
                if not TYPE_CHECKING:  #73 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #73 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #73 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                assert headers.support == RequiredProtection()  #73 (line in Coconut source)
            return _coconut_tail_call_of(Left)("unprotected header not supported")  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #75 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is True):  #75 (line in Coconut source)
                _coconut_case_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
            return _coconut_tail_call_of(parser(headers.unprotected[name]).__fmap__)(  #76 (line in Coconut source)
                lambda x: Just(HeaderParam(Unprotected(), x)))  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerOptional)  #58 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def headerRequired(  #83 (line in Coconut source)
    parser: _coconut.typing.Callable[[_A.Value], Either[str, _coconut_typevar_A_4]],  #84 (line in Coconut source)
    name: str,  #85 (line in Coconut source)
    headers: Headers  #86 (line in Coconut source)
    ) -> Either[str, HeaderParam[_coconut_typevar_A_4]]:  #87 (line in Coconut source)
    """
    headerRequired :: (FromJSON a, ProtectionSupport p) => Text -> Maybe Object -> Maybe Object -> Parser (HeaderParam p a)
    """  #90 (line in Coconut source)
    _coconut_case_match_to_1 = headerOptional(parser, name, headers)  #91 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #92 (line in Coconut source)
        _coconut_match_set_name_param = _coconut.unmatched  #92 (line in Coconut source)
        param = _coconut.unmatched  #92 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #92 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #92 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #92 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #92 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #92 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_2[0]  #92 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_1:  #92 (line in Coconut source)
        param = _coconut_match_set_name_param  #92 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #92 (line in Coconut source)
        return _coconut_tail_call_of(Right)(param)  #93 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #94 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #94 (line in Coconut source)
            message = _coconut.unmatched  #94 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #94 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #94 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                _coconut_case_match_check_1 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_1:  #94 (line in Coconut source)
            message = _coconut_match_set_name_message  #94 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #94 (line in Coconut source)
            return _coconut_tail_call_of(Left)(message)  #95 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f'missing required header "{name}"')  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerRequired)  #83 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def headerOptionalProtected(  #100 (line in Coconut source)
    parser: _coconut.typing.Callable[[_A.Value], Either[str, _coconut_typevar_A_5]],  #101 (line in Coconut source)
    name: str,  #102 (line in Coconut source)
    headers: Headers  #103 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_5]]:  #104 (line in Coconut source)
    """
    headerOptionalProtected :: FromJSON a => Text -> Maybe Object -> Maybe Object -> Parser (Maybe a)
    """  #107 (line in Coconut source)
    _coconut_case_match_to_2 = (name in headers.protected, name in headers.unprotected)  #108 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #109 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #109 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #109 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] is True) and (_coconut_case_match_to_2[1] is True):  #109 (line in Coconut source)
            _coconut_case_match_check_2 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #109 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #109 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f'duplicate header "{name}"')  #110 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #111 (line in Coconut source)
                assert _coconut_case_match_to_2[0] is not True  #111 (line in Coconut source)
                _coconut_case_match_to_2 = (_coconut_case_match_to_2[0], _coconut_case_match_to_2[1])  #111 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #111 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[1] is True):  #111 (line in Coconut source)
                _coconut_case_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #111 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #111 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f'header must be protected: "{name}"')  #112 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #113 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #113 (line in Coconut source)
                assert _coconut_case_match_to_2[1] is not True and _coconut_case_match_to_2[1] is not True  #113 (line in Coconut source)
                _coconut_case_match_to_2 = (_coconut_case_match_to_2[0], _coconut_case_match_to_2[1])  #113 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #113 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] is True):  #113 (line in Coconut source)
                _coconut_case_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #113 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #113 (line in Coconut source)
            return _coconut_tail_call_of(parser(headers.protected[name]).__fmap__)(Just)  #114 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #115 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerOptionalProtected)  #100 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def parseCrit(  #119 (line in Coconut source)
    reserved: _coconut.typing.Sequence[str],  #120 (line in Coconut source)
    extensions: _coconut.typing.Sequence[str],  #121 (line in Coconut source)
    headers: Headers,  #122 (line in Coconut source)
    crit: Maybe[_coconut.typing.Sequence[str]]  #123 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut.typing.Sequence[str]]]:  #124 (line in Coconut source)
    """
    parseCrit :: … => t0 Text -> t1 Text -> Object -> t2 (t3 Text) -> m (t2 (t3 Text))
    -- the parameters that whoever reads the header has to understand, which
    --  nothing is said to do here but the extensions
    """  #129 (line in Coconut source)
    _coconut_case_match_to_3 = crit  #130 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_match_set_name_names = _coconut.unmatched  #131 (line in Coconut source)
        names = _coconut.unmatched  #131 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #131 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #131 (line in Coconut source)
            _coconut_match_set_name_names = _coconut_match_temp_4[0]  #131 (line in Coconut source)
            _coconut_case_match_check_3 = True  #131 (line in Coconut source)
    if _coconut_case_match_check_3:  #131 (line in Coconut source)
        names = _coconut_match_set_name_names  #131 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            assert _coconut.isinstance(crit, Just)  #131 (line in Coconut source)
        wrong = [  #132 (line in Coconut source)
            reason  #133 (line in Coconut source)
            for name in names  #134 (line in Coconut source)
            for reason, bad in (  #135 (line in Coconut source)
                ("crit key is reserved", name in reserved),  #136 (line in Coconut source)
                ("crit key is not understood", name not in extensions), (  #137 (line in Coconut source)
                    "crit key is not present in headers",  #139 (line in Coconut source)
                    name not in headers.protected and name not in headers.unprotected))  #140 (line in Coconut source)
            if bad]  #143 (line in Coconut source)
        if not names:  #147 (line in Coconut source)
            return _coconut_tail_call_of(Left)("crit can't be empty")  #146 (line in Coconut source)
        if wrong:  #149 (line in Coconut source)
            return _coconut_tail_call_of(Left)(wrong[0])  #148 (line in Coconut source)
        return _coconut_tail_call_of(Right)(crit)  #150 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            assert not _coconut.isinstance(crit, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #152 (line in Coconut source)
        return _coconut_tail_call_of(Right)(crit)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCrit)  #119 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "Protection",  #157 (line in Coconut source)
    "RequiredProtection",  #159 (line in Coconut source)
    "Protected",  #160 (line in Coconut source)
    "Unprotected",  #161 (line in Coconut source)
    "HeaderParam",  #162 (line in Coconut source)
    "isProtected",  #163 (line in Coconut source)
    "newHeaderParamProtected",  #164 (line in Coconut source)
    "newHeaderParamUnprotected",  #165 (line in Coconut source)
    "Headers",  #166 (line in Coconut source)
    "headerOptional",  #167 (line in Coconut source)
    "headerRequired",  #168 (line in Coconut source)
    "headerOptionalProtected",  #169 (line in Coconut source)
    "parseCrit"]  #170 (line in Coconut source)
