#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb870a885

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Typeable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Typeable: runtime type representations, and type-safe casts.

typeOf(x) is x's type as a TypeRep, shown in Haskell's syntax:

    show(typeOf(Just([1, 2]))) == "Maybe [Integer]"
    show(typeOf((1, "a"))) == "(Integer,[Char])"
    show(typeRep(T.Callable[[int], bool])) == "Integer -> Bool"

Haskell knows every type statically; here typeOf finds a container's or a
generic data type's type arguments from its contents (the first element of
a list, the field of Just that has the type parameter, ...), so a type
argument it can't see (the elements of an empty list, or Nothing's
parameter) is Any, which matches any type in cast and fromDynamic. As with
the prelude's other type-directed functions (decode, random), the target
type is an argument: cast(int, x) rather than cast x :: Maybe Int.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #20 (line in Coconut source)
from collections.abc import Set as _Set  #20 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #20 (line in Coconut source)
from collections.abc import Callable as _abc_Callable  #20 (line in Coconut source)
from fractions import Fraction as _Fraction  #21 (line in Coconut source)

from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #24 (line in Coconut source)
from prelude.util import _union_of  #25 (line in Coconut source)
from prelude.util import unalias  #25 (line in Coconut source)


class TyCon(_coconut.typing.NamedTuple("TyCon", [("tyConName", 'str'), ("tyConModule", 'str')])):  #28 (line in Coconut source)
    """
    data TyCon
    -- a type constructor's name and module (Maybe from prelude.base.types)
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('tyConName', 'tyConModule')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        tyConName: str  #28 (line in Coconut source)
        tyConModule: str  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tyConName, tyConModule,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __show__(self) -> str:  #34 (line in Coconut source)
        return self.tyConName  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tyConName', 'tyConModule'))  #34 (line in Coconut source)

class TypeRep(_coconut.typing.NamedTuple("TypeRep", [("tycon", 'T.Any'), ("args", 'T.Tuple[TypeRep, ...]')])):  #37 (line in Coconut source)
    """
    data TypeRep
    -- a type: a type constructor (a Python class, T.Any, or a TypeVar)
    --  applied to type arguments
    """  #42 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('tycon', 'args')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        tycon: T.Any  #37 (line in Coconut source)
        args: T.Tuple[TypeRep, ...]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tycon, args,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    def __new__(cls, tycon: T.Any, args: T.Tuple[TypeRep, ...]=()):  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tycon, args))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #37 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0]}  #37 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __show__(self) -> str:  #44 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __str__(self) -> str:  #46 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #46 (line in Coconut source)


#: the Haskell names of Python's built-in types

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tycon', 'args'))  #46 (line in Coconut source)

_names: T.Dict[T.Any, str] = {bool: "Bool", int: "Integer", float: "Double", complex: "Complex Double", str: "[Char]", bytes: "ByteString", type(None): "()", _Fraction: "Rational", T.Any: "Any"}  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _con_name(tycon: T.Any) -> str:  #63 (line in Coconut source)
    if tycon in _names:  #64 (line in Coconut source)
        return _names[tycon]  #64 (line in Coconut source)
    if (isinstance)(tycon, T.TypeVar):  #64 (line in Coconut source)
        return _coconut_tail_call_of(tycon.__name__.removeprefix("_coconut_typevar_").rstrip("_0123456789").lower)()  #64 (line in Coconut source)
    if (isinstance)(tycon, type) and (issubclass)(tycon, _Mapping):  #64 (line in Coconut source)
        return "Map"  #64 (line in Coconut source)
    if (isinstance)(tycon, type) and (issubclass)(tycon, _Set):  #64 (line in Coconut source)
        return "Set"  #64 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(tycon, "__name__", repr(tycon))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_con_name)  #63 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _show_rep(d: int, rep: TypeRep) -> str:  #75 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #75 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #75 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(d: int, rep: TypeRep) -> None:  #75 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #75 (line in Coconut source)
            pass  #75 (line in Coconut source)
        else:  #75 (line in Coconut source)
            _coconut.match_must_be_total(rep)  #75 (line in Coconut source)

else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('2 d, rep', {"d": 'int', "rep": 'TypeRep', "return": 'str'})  #76 (line in Coconut source)
    def _show_rep(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #75 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #75 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #75 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if not TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 2)  #78 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    tycon = _coconut_sentinel  #78 (line in Coconut source)
                    args = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, TypeRep):  #78 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, TypeRep, 'TypeRep', 2)  #78 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_1[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_1[1]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #78 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #78 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #78 (line in Coconut source)
                        args = _coconut_match_set_name_args  #78 (line in Coconut source)
                if _coconut_match_check_0 and not (tycon is tuple):  #78 (line in Coconut source)
                    _coconut_match_check_0 = False  #78 (line in Coconut source)

            if _coconut_match_check_0:  #78 (line in Coconut source)

                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        assert tycon is tuple  #78 (line in Coconut source)
                    return "(" + ",".join((_show_rep(0, a) for a in args)) + ")"  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                _coconut_match_temp_2 = False  #79 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut_sentinel  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                    tycon = _coconut_sentinel  #79 (line in Coconut source)
                    elem = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, TypeRep):  #79 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, TypeRep, 'TypeRep', 2)  #79 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_4[0]  #79 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[1]  #79 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 1):  #79 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #79 (line in Coconut source)
                                _coconut_match_set_name_elem = _coconut_match_temp_5[0]  #79 (line in Coconut source)
                                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #79 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #79 (line in Coconut source)
                    if _coconut_match_set_name_elem is not _coconut_sentinel:  #79 (line in Coconut source)
                        elem = _coconut_match_set_name_elem  #79 (line in Coconut source)
                if _coconut_match_check_0 and not (tycon is list):  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_2):  #79 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)

            if _coconut_match_check_0:  #79 (line in Coconut source)

                    if TYPE_CHECKING:  #79 (line in Coconut source)
                        assert tycon is list  #79 (line in Coconut source)
                    return "[" + _show_rep(0, elem) + "]"  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
                _coconut_match_temp_6 = False  #80 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                    d = _coconut_sentinel  #80 (line in Coconut source)
                    tycon = _coconut_sentinel  #80 (line in Coconut source)
                    arg = _coconut_sentinel  #80 (line in Coconut source)
                    res = _coconut_sentinel  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, TypeRep):  #80 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, TypeRep, 'TypeRep', 2)  #80 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_8[0]  #80 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8[1]  #80 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_9, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #80 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)  #80 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_9[0]  #80 (line in Coconut source)
                                _coconut_match_set_name_res = _coconut_match_temp_9[1]  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    if _coconut_match_set_name_d is not _coconut_sentinel:  #80 (line in Coconut source)
                        d = _coconut_match_set_name_d  #80 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #80 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #80 (line in Coconut source)
                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #80 (line in Coconut source)
                    if _coconut_match_set_name_res is not _coconut_sentinel:  #80 (line in Coconut source)
                        res = _coconut_match_set_name_res  #80 (line in Coconut source)
                if _coconut_match_check_0 and not (tycon is _Callable):  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_6):  #80 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

            if _coconut_match_check_0:  #80 (line in Coconut source)

                    if TYPE_CHECKING:  #80 (line in Coconut source)
                        assert tycon is _Callable  #80 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                _coconut_match_temp_10 = False  #83 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                    tycon = _coconut_sentinel  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, TypeRep):  #83 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, TypeRep, 'TypeRep', 2)  #83 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_12[0]  #83 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[1]  #83 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 0):  #83 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #83 (line in Coconut source)
                                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                    _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #83 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #83 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_10):  #83 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

            if _coconut_match_check_0:  #83 (line in Coconut source)

                    return _coconut_tail_call_of(_con_name)(tycon)  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                    d = _coconut_sentinel  #84 (line in Coconut source)
                    tycon = _coconut_sentinel  #84 (line in Coconut source)
                    args = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, TypeRep):  #84 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, TypeRep, 'TypeRep', 2)  #84 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_15[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_15[1]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    if _coconut_match_set_name_d is not _coconut_sentinel:  #84 (line in Coconut source)
                        d = _coconut_match_set_name_d  #84 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #84 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #84 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #84 (line in Coconut source)
                        args = _coconut_match_set_name_args  #84 (line in Coconut source)

            if _coconut_match_check_0:  #84 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(d > 10, " ".join([_con_name(tycon),] + [_show_rep(11, a) for a in args]))  #84 (line in Coconut source)



        if _coconut_match_check_0 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_rep:', _coconut_match_args)  #75 (line in Coconut source)




def _paren(cond: bool, s: str) -> str:  #87 (line in Coconut source)
    return "(" + s + ")" if cond else s  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #87 (line in Coconut source)


class _Callable():  #90 (line in Coconut source)
    """The type constructor of function types (shown as ->)."""  #91 (line in Coconut source)


_any: TypeRep = TypeRep(T.Any)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


def _fun_rep(params: T.List[TypeRep], result: TypeRep) -> TypeRep:  #97 (line in Coconut source)
    """The curried function type params[0] -> params[1] -> ... -> result."""  #98 (line in Coconut source)
    return reduce(lambda acc, p: TypeRep(_Callable, (p, acc)), reversed(params), result)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fun_rep)  #97 (line in Coconut source)


def typeRep(tp: T.Any) -> TypeRep:  #102 (line in Coconut source)
    """
    typeRep :: forall a. Typeable a => TypeRep a
    -- the TypeRep of a type, given as a class or a typing annotation:
    --  typeRep(T.List[int]) is [Integer], and typeRep(Just) is Maybe
    """  #107 (line in Coconut source)
    return (lambda u: _type_rep(T.get_origin(u), T.get_args(u), u))(unalias(tp))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRep)  #102 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _type_rep(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> TypeRep:  #111 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'TypeRep'})  #112 (line in Coconut source)
    def _type_rep(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #111 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #111 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #111 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_1:  #113 (line in Coconut source)
            if not TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut_match_args_len == 3)  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                _coconut_match_temp_16 = False  #113 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #113 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_sentinel  #113 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    origin = _coconut_sentinel  #113 (line in Coconut source)
                    params = _coconut_sentinel  #113 (line in Coconut source)
                    result = _coconut_sentinel  #113 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #113 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #113 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #113 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_17[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_17[1]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
                if _coconut_match_check_1:  #113 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #113 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #113 (line in Coconut source)
                    if _coconut_match_set_name_params is not _coconut_sentinel:  #113 (line in Coconut source)
                        params = _coconut_match_set_name_params  #113 (line in Coconut source)
                    if _coconut_match_set_name_result is not _coconut_sentinel:  #113 (line in Coconut source)
                        result = _coconut_match_set_name_result  #113 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is _abc_Callable and (isinstance)(params, list)):  #113 (line in Coconut source)
                    _coconut_match_check_1 = False  #113 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_16):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _type_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

            if _coconut_match_check_1:  #113 (line in Coconut source)

                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        assert origin is _abc_Callable and (isinstance)(params, list)  #113 (line in Coconut source)
                    return _coconut_tail_call_of(_fun_rep)([typeRep(p) for p in params], typeRep(result))  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                _coconut_match_temp_18 = False  #115 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    origin = _coconut_sentinel  #115 (line in Coconut source)
                    elem = _coconut_sentinel  #115 (line in Coconut source)
                    rest = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #115 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #115 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_19[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #115 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #115 (line in Coconut source)
                    if _coconut_match_set_name_elem is not _coconut_sentinel:  #115 (line in Coconut source)
                        elem = _coconut_match_set_name_elem  #115 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #115 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #115 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is tuple and rest is Ellipsis):  #115 (line in Coconut source)
                    _coconut_match_check_1 = False  #115 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_18):  #115 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _type_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

            if _coconut_match_check_1:  #115 (line in Coconut source)

                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        assert origin is tuple and rest is Ellipsis  #115 (line in Coconut source)
                    return TypeRep(list, (typeRep(elem),))  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                origin = _coconut_sentinel  #116 (line in Coconut source)
                args = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #116 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #116 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #116 (line in Coconut source)
                    args = _coconut_match_set_name_args  #116 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is not None):  #116 (line in Coconut source)
                _coconut_match_check_1 = False  #116 (line in Coconut source)

            if _coconut_match_check_1:  #116 (line in Coconut source)

                    if TYPE_CHECKING:  #116 (line in Coconut source)
                        assert origin is not None  #116 (line in Coconut source)
                    return TypeRep(_canonical(origin), tuple(map(typeRep, args)))  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                tp = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                if _coconut_match_args[0] is None:  #117 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #117 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_20  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #117 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #117 (line in Coconut source)
            if _coconut_match_check_1 and not (tp is None):  #117 (line in Coconut source)
                _coconut_match_check_1 = False  #117 (line in Coconut source)

            if _coconut_match_check_1:  #117 (line in Coconut source)

                    if TYPE_CHECKING:  #117 (line in Coconut source)
                        assert tp is None  #117 (line in Coconut source)
                    return TypeRep(type(None))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                tp = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                if _coconut_match_args[0] is None:  #118 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #118 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, type):  #118 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_21  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #118 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #118 (line in Coconut source)

            if _coconut_match_check_1:  #118 (line in Coconut source)

                    return TypeRep(_canonical(tp))  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                tp = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                if _coconut_match_args[0] is None:  #119 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #119 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_22  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #119 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #119 (line in Coconut source)

            if _coconut_match_check_1:  #119 (line in Coconut source)

                    return TypeRep(tp)  #119 (line in Coconut source)



        if _coconut_match_check_1 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_rep:', _coconut_match_args)  #111 (line in Coconut source)




def _canonical(cls: type) -> T.Any:  #122 (line in Coconut source)
    """The type constructor for cls: a union variant's union, or a container type's Haskell type."""  #123 (line in Coconut source)
    return (union if (union := _union_of(cls)) is not None else list if (issubclass)(cls, _Sequence) and not (issubclass)(cls, (str, bytes, tuple)) else dict if (issubclass)(cls, _Mapping) else frozenset if (issubclass)(cls, _Set) else cls)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #122 (line in Coconut source)


def _arg_from_fields(x: T.Any, param: T.TypeVar) -> TypeRep:  #134 (line in Coconut source)
    """The type argument for param in x: the type of x's first field whose annotation is param."""  #135 (line in Coconut source)
    try:  #136 (line in Coconut source)
        hints = T.get_type_hints(type(x))  #137 (line in Coconut source)
    except Exception:  #138 (line in Coconut source)
        return _any  #139 (line in Coconut source)
    return next((typeOf(getattr(x, name)) for name in getattr(x, "_fields", ()) if hints.get(name) is param), _any)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg_from_fields)  #134 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _first_rep(xs: T.Any) -> TypeRep:  #143 (line in Coconut source)
    if xs:  #143 (line in Coconut source)
        return _coconut_tail_call_of(typeOf)(next(iter(xs)))  #143 (line in Coconut source)
    return _any  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_rep)  #143 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def typeOf(x: T.Any) -> TypeRep:  #146 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #146 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'TypeRep'})  #149 (line in Coconut source)
    def typeOf(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #146 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #146 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #146 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #146 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                x = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, bool):  #151 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)

            if _coconut_match_check_2:  #151 (line in Coconut source)

                    return TypeRep(bool)  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #152 (line in Coconut source)
                x = _coconut_sentinel  #152 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_24):  #152 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #152 (line in Coconut source)
                    x = _coconut_match_set_name_x  #152 (line in Coconut source)

            if _coconut_match_check_2:  #152 (line in Coconut source)

                    return TypeRep(tuple, tuple(map(typeOf, x)))  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                x = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, (str, bytes)):  #153 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #153 (line in Coconut source)
                    x = _coconut_match_set_name_x  #153 (line in Coconut source)

            if _coconut_match_check_2:  #153 (line in Coconut source)

                    return TypeRep(type(x))  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                x = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #154 (line in Coconut source)
                    x = _coconut_match_set_name_x  #154 (line in Coconut source)
            if _coconut_match_check_2 and not (hasattr(x, "_fields") and getattr(type(x), "__parameters__", ())):  #154 (line in Coconut source)
                _coconut_match_check_2 = False  #154 (line in Coconut source)

            if _coconut_match_check_2:  #154 (line in Coconut source)

                    if TYPE_CHECKING:  #154 (line in Coconut source)
                        assert hasattr(x, "_fields") and getattr(type(x), "__parameters__", ())  #154 (line in Coconut source)
                    tycon = _canonical(type(x))  #155 (line in Coconut source)
                    return TypeRep(tycon, tuple((_arg_from_fields(x, p) for p in tycon.__parameters__)))  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, _Mapping):  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)

            if _coconut_match_check_2:  #157 (line in Coconut source)

                    k, v = next(iter(x.items())) if x else (None, None)  #158 (line in Coconut source)
                    return TypeRep(dict, (typeOf(k), typeOf(v)) if x else (_any, _any))  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, (list, _Set)):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  #160 (line in Coconut source)

            if _coconut_match_check_2:  #160 (line in Coconut source)

                    return TypeRep(_canonical(type(x)), (_first_rep(x),))  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                x = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #161 (line in Coconut source)
                    x = _coconut_match_set_name_x  #161 (line in Coconut source)
            if _coconut_match_check_2 and not (callable(x) and not isinstance(x, type)):  #161 (line in Coconut source)
                _coconut_match_check_2 = False  #161 (line in Coconut source)

            if _coconut_match_check_2:  #161 (line in Coconut source)

                    if TYPE_CHECKING:  #161 (line in Coconut source)
                        assert callable(x) and not isinstance(x, type)  #161 (line in Coconut source)
                    return _coconut_tail_call_of(_function_rep)(x)  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                x = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #162 (line in Coconut source)
                    x = _coconut_match_set_name_x  #162 (line in Coconut source)

            if _coconut_match_check_2:  #162 (line in Coconut source)

                    return TypeRep(_canonical(type(x)))  #162 (line in Coconut source)



        if _coconut_match_check_2 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOf:', _coconut_match_args)  #146 (line in Coconut source)




@_coconut_tco  #165 (line in Coconut source)
def _function_rep(func: T.Any) -> TypeRep:  #165 (line in Coconut source)
    """A function's type, from its annotations (Any where it has none)."""  #166 (line in Coconut source)
    import inspect as _inspect  #167 (line in Coconut source)
    try:  #168 (line in Coconut source)
        hints = T.get_type_hints(func)  #169 (line in Coconut source)
        params = _inspect.signature(func).parameters  #170 (line in Coconut source)
    except Exception:  #171 (line in Coconut source)
        return TypeRep(_Callable, (_any, _any))  #172 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)([typeRep(hints[p]) if p in hints else _any for p in params] or [TypeRep(type(None)),], typeRep(hints["return"]) if "return" in hints else _any)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_rep)  #165 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    def _matches(have: TypeRep, want: TypeRep) -> bool:  #179 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #179 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #179 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(have: TypeRep, want: TypeRep) -> None:  #179 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep):  #179 (line in Coconut source)
            if _coconut.isinstance(want, TypeRep):  #179 (line in Coconut source)
                pass  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                _coconut.match_must_be_total(want)  #179 (line in Coconut source)
        else:  #179 (line in Coconut source)
            _coconut.match_must_be_total(have)  #179 (line in Coconut source)

else:  #179 (line in Coconut source)
    @_coconut_match_params('2 have, want', {"have": 'TypeRep', "want": 'TypeRep', "return": 'bool'})  #179 (line in Coconut source)
    def _matches(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #179 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #179 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #179 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #179 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_3:  #182 (line in Coconut source)
            if not TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_match_args_len == 2)  #182 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
                _coconut_match_set_name_have_con = _coconut_sentinel  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    have_con = _coconut_sentinel  #182 (line in Coconut source)
                if _coconut_match_args_len == 2:  #182 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, TypeRep):  #182 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, TypeRep, 'TypeRep', 2)  #182 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #182 (line in Coconut source)
                            _coconut_match_set_name_have_con = _coconut_match_temp_32[0]  #182 (line in Coconut source)
                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                _coconut_match_check_3 = True  #182 (line in Coconut source)
                if _coconut_match_check_3:  #182 (line in Coconut source)
                    if _coconut_match_set_name_have_con is not _coconut_sentinel:  #182 (line in Coconut source)
                        have_con = _coconut_match_set_name_have_con  #182 (line in Coconut source)
                if _coconut_match_check_3 and not (have_con is T.Any):  #182 (line in Coconut source)
                    _coconut_match_check_3 = False  #182 (line in Coconut source)

            if _coconut_match_check_3:  #182 (line in Coconut source)

                    if TYPE_CHECKING:  #182 (line in Coconut source)
                        assert have_con is T.Any  #182 (line in Coconut source)
                    return True  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #183 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
                _coconut_match_set_name_want_con = _coconut_sentinel  #183 (line in Coconut source)
                if TYPE_CHECKING:  #183 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                    want_con = _coconut_sentinel  #183 (line in Coconut source)
                if _coconut_match_args_len == 2:  #183 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #183 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, TypeRep):  #183 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_33, TypeRep, 'TypeRep', 2)  #183 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #183 (line in Coconut source)
                            _coconut_match_set_name_want_con = _coconut_match_temp_34[0]  #183 (line in Coconut source)
                            if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                _coconut_match_check_3 = True  #183 (line in Coconut source)
                if _coconut_match_check_3:  #183 (line in Coconut source)
                    if _coconut_match_set_name_want_con is not _coconut_sentinel:  #183 (line in Coconut source)
                        want_con = _coconut_match_set_name_want_con  #183 (line in Coconut source)
                if _coconut_match_check_3 and not (want_con is T.Any or (isinstance)(want_con, T.TypeVar)):  #183 (line in Coconut source)
                    _coconut_match_check_3 = False  #183 (line in Coconut source)

            if _coconut_match_check_3:  #183 (line in Coconut source)

                    if TYPE_CHECKING:  #183 (line in Coconut source)
                        assert want_con is T.Any or (isinstance)(want_con, T.TypeVar)  #183 (line in Coconut source)
                    return True  #183 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)) and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #184 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
                _coconut_match_set_name_have_con = _coconut_sentinel  #184 (line in Coconut source)
                _coconut_match_set_name_have_args = _coconut_sentinel  #184 (line in Coconut source)
                _coconut_match_set_name_want_con = _coconut_sentinel  #184 (line in Coconut source)
                _coconut_match_set_name_want_args = _coconut_sentinel  #184 (line in Coconut source)
                if TYPE_CHECKING:  #184 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #184 (line in Coconut source)
                    have_con = _coconut_sentinel  #184 (line in Coconut source)
                    have_args = _coconut_sentinel  #184 (line in Coconut source)
                    want_con = _coconut_sentinel  #184 (line in Coconut source)
                    want_args = _coconut_sentinel  #184 (line in Coconut source)
                if _coconut_match_args_len == 2:  #184 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #184 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #184 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_35, TypeRep)) and (_coconut.isinstance(_coconut_match_temp_36, TypeRep)):  #184 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_35, TypeRep, 'TypeRep', 2)  #184 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_36, TypeRep, 'TypeRep', 2)  #184 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #184 (line in Coconut source)
                            _coconut_match_set_name_have_con = _coconut_match_temp_37[0]  #184 (line in Coconut source)
                            _coconut_match_set_name_have_args = _coconut_match_temp_37[1]  #184 (line in Coconut source)
                            _coconut_match_set_name_want_con = _coconut_match_temp_38[0]  #184 (line in Coconut source)
                            _coconut_match_set_name_want_args = _coconut_match_temp_38[1]  #184 (line in Coconut source)
                            if not _coconut_match_kwargs:  #184 (line in Coconut source)
                                _coconut_match_check_3 = True  #184 (line in Coconut source)
                if _coconut_match_check_3:  #184 (line in Coconut source)
                    if _coconut_match_set_name_have_con is not _coconut_sentinel:  #184 (line in Coconut source)
                        have_con = _coconut_match_set_name_have_con  #184 (line in Coconut source)
                    if _coconut_match_set_name_have_args is not _coconut_sentinel:  #184 (line in Coconut source)
                        have_args = _coconut_match_set_name_have_args  #184 (line in Coconut source)
                    if _coconut_match_set_name_want_con is not _coconut_sentinel:  #184 (line in Coconut source)
                        want_con = _coconut_match_set_name_want_con  #184 (line in Coconut source)
                    if _coconut_match_set_name_want_args is not _coconut_sentinel:  #184 (line in Coconut source)
                        want_args = _coconut_match_set_name_want_args  #184 (line in Coconut source)

            if _coconut_match_check_3:  #184 (line in Coconut source)

                    return have_con == want_con and (not want_args or len(have_args) == len(want_args) and all((_matches(h, w) for h, w in zip(have_args, want_args))))  #185 (line in Coconut source)



        if _coconut_match_check_3 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matches:', _coconut_match_args)  #179 (line in Coconut source)




@_coconut_tco  #191 (line in Coconut source)
def cast(tp: T.Any, x: T.Any) -> Maybe:  #191 (line in Coconut source)
    """
    cast :: forall a b. (Typeable a, Typeable b) => a -> Maybe b
    -- Just(x) if x has type tp, else Nothing; e.g. cast(int, 1) == Just(1)
    --  and cast(str, 1) == Nothing
    """  #196 (line in Coconut source)
    if _matches(typeOf(x), typeRep(tp)):  #197 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #197 (line in Coconut source)
    return nothing  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cast)  #191 (line in Coconut source)


class Refl(_coconut.collections.namedtuple("Refl", ())):  #200 (line in Coconut source)
    """
    data a :~: b where Refl :: a :~: a
    -- the evidence eqT gives that two types are the same
    """  #204 (line in Coconut source)


#: data (a :: k1) :~~: (b :: k2) where HRefl :: a :~~: a
#: -- Python's types don't have kinds, so it's the same as Refl
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ()  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)

HRefl = Refl  #209 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def eqTypeRep(a: TypeRep, b: TypeRep) -> Maybe[Refl]:  #212 (line in Coconut source)
    """
    eqTypeRep :: TypeRep a -> TypeRep b -> Maybe (a :~~: b)
    """  #215 (line in Coconut source)
    if a == b:  #216 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #216 (line in Coconut source)
    return nothing  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqTypeRep)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def eqT(a: T.Any, b: T.Any) -> Maybe:  #219 (line in Coconut source)
    """
    eqT :: forall a b. (Typeable a, Typeable b) => Maybe (a :~: b)
    -- Just(Refl()) if a and b are the same type
    """  #223 (line in Coconut source)
    if typeRep(a) == typeRep(b):  #224 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #224 (line in Coconut source)
    return nothing  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqT)  #219 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def _tycon_name(rep: TypeRep) -> str:  #227 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #227 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(rep: TypeRep) -> None:  #227 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #227 (line in Coconut source)
            pass  #227 (line in Coconut source)
        else:  #227 (line in Coconut source)
            _coconut.match_must_be_total(rep)  #227 (line in Coconut source)

else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('1 rep', {"rep": 'TypeRep', "return": 'str'})  #228 (line in Coconut source)
    def _tycon_name(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #227 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #227 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #227 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_4:  #229 (line in Coconut source)
            if not TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut_match_args_len == 1)  #229 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #229 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #229 (line in Coconut source)
                if TYPE_CHECKING:  #229 (line in Coconut source)
                    tycon = _coconut_sentinel  #229 (line in Coconut source)
                if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, TypeRep):  #229 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, TypeRep, 'TypeRep', 2)  #229 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_40[0]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_4 = True  #229 (line in Coconut source)
                if _coconut_match_check_4:  #229 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #229 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #229 (line in Coconut source)
                if _coconut_match_check_4 and not (tycon is list):  #229 (line in Coconut source)
                    _coconut_match_check_4 = False  #229 (line in Coconut source)

            if _coconut_match_check_4:  #229 (line in Coconut source)

                    if TYPE_CHECKING:  #229 (line in Coconut source)
                        assert tycon is list  #229 (line in Coconut source)
                    return "[]"  #229 (line in Coconut source)

        if not _coconut_match_check_4:  #230 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                    tycon = _coconut_sentinel  #230 (line in Coconut source)
                    args = _coconut_sentinel  #230 (line in Coconut source)
                if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #230 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, TypeRep):  #230 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, TypeRep, 'TypeRep', 2)  #230 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #230 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_42[0]  #230 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_42[1]  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_4 = True  #230 (line in Coconut source)
                if _coconut_match_check_4:  #230 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #230 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #230 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #230 (line in Coconut source)
                        args = _coconut_match_set_name_args  #230 (line in Coconut source)
                if _coconut_match_check_4 and not (tycon is tuple):  #230 (line in Coconut source)
                    _coconut_match_check_4 = False  #230 (line in Coconut source)

            if _coconut_match_check_4:  #230 (line in Coconut source)

                    if TYPE_CHECKING:  #230 (line in Coconut source)
                        assert tycon is tuple  #230 (line in Coconut source)
                    return "(" + "," * max(len(args) - 1, 0) + ")"  #230 (line in Coconut source)

        if not _coconut_match_check_4:  #231 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                    tycon = _coconut_sentinel  #231 (line in Coconut source)
                if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #231 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, TypeRep):  #231 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, TypeRep, 'TypeRep', 2)  #231 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #231 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_44[0]  #231 (line in Coconut source)
                            if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                _coconut_match_check_4 = True  #231 (line in Coconut source)
                if _coconut_match_check_4:  #231 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #231 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #231 (line in Coconut source)
                if _coconut_match_check_4 and not (tycon is _Callable):  #231 (line in Coconut source)
                    _coconut_match_check_4 = False  #231 (line in Coconut source)

            if _coconut_match_check_4:  #231 (line in Coconut source)

                    if TYPE_CHECKING:  #231 (line in Coconut source)
                        assert tycon is _Callable  #231 (line in Coconut source)
                    return "FUN"  #231 (line in Coconut source)

        if not _coconut_match_check_4:  #232 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #232 (line in Coconut source)
                if TYPE_CHECKING:  #232 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                    tycon = _coconut_sentinel  #232 (line in Coconut source)
                if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #232 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, TypeRep):  #232 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, TypeRep, 'TypeRep', 2)  #232 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #232 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_46[0]  #232 (line in Coconut source)
                            if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                _coconut_match_check_4 = True  #232 (line in Coconut source)
                if _coconut_match_check_4:  #232 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #232 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #232 (line in Coconut source)

            if _coconut_match_check_4:  #232 (line in Coconut source)

                    return _coconut_tail_call_of(_con_name)(tycon)  #232 (line in Coconut source)



        if _coconut_match_check_4 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tycon_name:', _coconut_match_args)  #227 (line in Coconut source)




def typeRepTyCon(rep: TypeRep) -> TyCon:  #235 (line in Coconut source)
    """
    typeRepTyCon :: TypeRep -> TyCon
    """  #238 (line in Coconut source)
    return TyCon(_tycon_name(rep), getattr(rep.tycon, "__module__", "builtins"))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepTyCon)  #235 (line in Coconut source)


def typeRepArgs(rep: TypeRep) -> T.List[TypeRep]:  #242 (line in Coconut source)
    """
    typeRepArgs :: TypeRep -> [TypeRep]
    """  #245 (line in Coconut source)
    return list(rep.args)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepArgs)  #242 (line in Coconut source)


def splitTyConApp(rep: TypeRep) -> (_coconut.typing.Tuple[TyCon, T.List[TypeRep]]):  #249 (line in Coconut source)
    """
    splitTyConApp :: TypeRep -> (TyCon, [TypeRep])
    """  #252 (line in Coconut source)
    return (typeRepTyCon(rep), typeRepArgs(rep))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitTyConApp)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def funResultTy(fun: TypeRep, arg: TypeRep) -> Maybe:  #256 (line in Coconut source)
    """
    funResultTy :: TypeRep -> TypeRep -> Maybe TypeRep
    -- the result type of applying a function of type fun to an arg
    """  #260 (line in Coconut source)
    if fun.tycon is _Callable and _matches(arg, fun.args[0]):  #261 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fun.args[1])  #261 (line in Coconut source)
    return nothing  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funResultTy)  #256 (line in Coconut source)


def showsTypeRep(rep: TypeRep) -> T.Any:  #264 (line in Coconut source)
    """
    showsTypeRep :: TypeRep -> ShowS
    """  #267 (line in Coconut source)
    return lambda s: _show_rep(0, rep) + s  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsTypeRep)  #264 (line in Coconut source)


def tyConName(tycon: TyCon) -> str:  #271 (line in Coconut source)
    return tycon.tyConName  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConName)  #271 (line in Coconut source)


def tyConModule(tycon: TyCon) -> str:  #274 (line in Coconut source)
    return tycon.tyConModule  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConModule)  #274 (line in Coconut source)


heqT = eqT  #277 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def gcast(from_: T.Any, to: T.Any, x: T.Any) -> Maybe:  #280 (line in Coconut source)
    """
    gcast :: forall a b t. (Typeable a, Typeable b) => t a -> Maybe (t b)
    -- Just(x) if from_ and to are the same type (a value of type t(a), such
    --  as a function, often can't say what a is, so this takes both types)
    """  #285 (line in Coconut source)
    if typeRep(from_) == typeRep(to):  #286 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #286 (line in Coconut source)
    return nothing  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcast)  #280 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def mkFunTy(arg: TypeRep, res: TypeRep) -> TypeRep:  #289 (line in Coconut source)
    """
    mkFunTy :: TypeRep -> TypeRep -> TypeRep
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)([arg,], res)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFunTy)  #289 (line in Coconut source)


def tyConPackage(tycon: TyCon) -> str:  #296 (line in Coconut source)
    """
    tyConPackage :: TyCon -> String
    -- the top-level package of the type's module
    """  #300 (line in Coconut source)
    return tycon.tyConModule.partition(".")[0]  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConPackage)  #296 (line in Coconut source)


def rnfTypeRep(rep: TypeRep) -> T.Tuple[()]:  #304 (line in Coconut source)
    """
    rnfTypeRep :: TypeRep -> ()
    -- (Python has already evaluated rep)
    """  #308 (line in Coconut source)
    return ()  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnfTypeRep)  #304 (line in Coconut source)


__all__ = ["TypeRep", "TyCon", "typeOf", "typeRep", "cast", "eqT", "Refl", "typeRepTyCon", "typeRepArgs", "splitTyConApp", "funResultTy", "showsTypeRep", "tyConName", "tyConModule", "HRefl", "eqTypeRep", "heqT", "gcast", "mkFunTy", "tyConPackage", "rnfTypeRep"]  #312 (line in Coconut source)
