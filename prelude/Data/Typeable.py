#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf625b98c

# Compiled with Coconut version 3.3.1-post_dev14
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
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tyConName, tyConModule,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __show__(self) -> str:  #34 (line in Coconut source)
        return self.tyConName  #34 (line in Coconut source)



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
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tycon, args,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    def __new__(cls, tycon: T.Any, args: T.Tuple[TypeRep, ...]=()):  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tycon, args))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #37 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __show__(self) -> str:  #44 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __str__(self) -> str:  #46 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #46 (line in Coconut source)


#: the Haskell names of Python's built-in types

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
else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_mark_as_match  #76 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_sentinel  #78 (line in Coconut source)
                tycon = _coconut_sentinel  #78 (line in Coconut source)
                args = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #78 (line in Coconut source)
                _coconut_match_temp_2 = TypeRep  #78 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_2)):  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_2, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_2)  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_check_0 = False  #78 (line in Coconut source)
                if not _coconut_match_check_0:  #78 (line in Coconut source)
                    _coconut_match_set_name_tycon = _coconut_sentinel  #78 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #78 (line in Coconut source)
                    if _coconut_match_temp_1:  #78 (line in Coconut source)
                        if TYPE_CHECKING:  #78 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_0, TypeRep)  #78 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0  #78 (line in Coconut source)
                        else:  #78 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #78 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) >= 2:  #78 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_3[1]  #78 (line in Coconut source)
                            _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 2  #78 (line in Coconut source)
                            if _coconut_match_temp_4:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        if _coconut_match_set_name_tycon is not _coconut_sentinel:  #78 (line in Coconut source)
                            tycon = _coconut_match_set_name_tycon  #78 (line in Coconut source)
                        if _coconut_match_set_name_args is not _coconut_sentinel:  #78 (line in Coconut source)
                            args = _coconut_match_set_name_args  #78 (line in Coconut source)

                if not _coconut_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                    if not _coconut_match_temp_1:  #78 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_self_match(TypeRep, _coconut_match_temp_0)  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        _coconut_match_check_0 = False  #78 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                            if _coconut_match_temp_5:  #78 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)

                        if not _coconut_match_check_0:  #78 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_sentinel  #78 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_sentinel  #78 (line in Coconut source)
                            if not _coconut_match_temp_5:  #78 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #78 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_6) is not _coconut.tuple:  #78 (line in Coconut source)
                                    raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #78 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_6) < 2:  #78 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #78 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_6[0], _coconut_sentinel)  #78 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_6[1], _coconut_sentinel)  #78 (line in Coconut source)
                                if (_coconut_match_temp_7 is not _coconut_sentinel) and (_coconut_match_temp_8 is not _coconut_sentinel):  #78 (line in Coconut source)
                                    _coconut_match_set_name_tycon = _coconut_match_temp_7  #78 (line in Coconut source)
                                    _coconut_match_set_name_args = _coconut_match_temp_8  #78 (line in Coconut source)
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
            if not TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 2)  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_sentinel  #79 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_sentinel  #79 (line in Coconut source)
                    tycon = _coconut_sentinel  #79 (line in Coconut source)
                    elem = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #79 (line in Coconut source)
                    _coconut_match_temp_11 = TypeRep  #79 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, _coconut_match_temp_11)):  #79 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                _coconut_match_temp_12 = False  #79 (line in Coconut source)
                _coconut_match_temp_13 = False  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_0:  #79 (line in Coconut source)
                        _coconut_match_temp_14 = False  #79 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_sentinel  #79 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_sentinel  #79 (line in Coconut source)
                        if _coconut_match_temp_10:  #79 (line in Coconut source)
                            if TYPE_CHECKING:  #79 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_9, TypeRep)  #79 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_9  #79 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15  #79 (line in Coconut source)
                            else:  #79 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_9  #79 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_tuple_getitem(_coconut_match_temp_15, _coconut_all_fields)  #79 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_16) >= 2:  #79 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_match_temp_16[0]  #79 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_16[1]  #79 (line in Coconut source)
                                _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_16) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_15, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_16) <= _coconut.len(_coconut.getattr(_coconut_match_temp_15, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_15, "_coconut_data_defaults", {}) and _coconut_match_temp_16[i] == _coconut.getattr(_coconut_match_temp_15, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_15, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_15, "__match_args__") else _coconut.len(_coconut_match_temp_16) == 2  #79 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 1) and (_coconut_match_temp_18):  #79 (line in Coconut source)
                                    _coconut_match_temp_14 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #79 (line in Coconut source)
                                    _coconut_match_set_name_elem = _coconut_match_temp_17[0]  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)
                        if _coconut_match_check_0:  #79 (line in Coconut source)
                            if _coconut_match_set_name_tycon is not _coconut_sentinel:  #79 (line in Coconut source)
                                tycon = _coconut_match_set_name_tycon  #79 (line in Coconut source)
                            if _coconut_match_set_name_elem is not _coconut_sentinel:  #79 (line in Coconut source)
                                elem = _coconut_match_set_name_elem  #79 (line in Coconut source)
                        if _coconut_match_check_0 and (_coconut_match_temp_14):  #79 (line in Coconut source)
                            _coconut_match_temp_12 = True  #79 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #79 (line in Coconut source)
                        if not _coconut_match_temp_10:  #79 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_self_match(TypeRep, _coconut_match_temp_9)  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                        _coconut_match_temp_20 = False  #79 (line in Coconut source)
                        if _coconut_match_check_0:  #79 (line in Coconut source)
                            _coconut_match_check_0 = False  #79 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                if _coconut_match_temp_19:  #79 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)

                            if not _coconut_match_check_0:  #79 (line in Coconut source)
                                _coconut_match_temp_21 = False  #79 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_sentinel  #79 (line in Coconut source)
                                _coconut_match_set_name_elem = _coconut_sentinel  #79 (line in Coconut source)
                                if not _coconut_match_temp_19:  #79 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_22) is not _coconut.tuple:  #79 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #79 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_22) < 2:  #79 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #79 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_9, _coconut_match_temp_22[0], _coconut_sentinel)  #79 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_9, _coconut_match_temp_22[1], _coconut_sentinel)  #79 (line in Coconut source)
                                    if (_coconut_match_temp_23 is not _coconut_sentinel) and (_coconut_match_temp_24 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_24, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 1):  #79 (line in Coconut source)
                                        _coconut_match_set_name_tycon = _coconut_match_temp_23  #79 (line in Coconut source)
                                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)  #79 (line in Coconut source)
                                        _coconut_match_set_name_elem = _coconut_match_temp_24[0]  #79 (line in Coconut source)
                                        _coconut_match_check_0 = True  #79 (line in Coconut source)
                                if _coconut_match_check_0:  #79 (line in Coconut source)
                                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #79 (line in Coconut source)
                                        tycon = _coconut_match_set_name_tycon  #79 (line in Coconut source)
                                    if _coconut_match_set_name_elem is not _coconut_sentinel:  #79 (line in Coconut source)
                                        elem = _coconut_match_set_name_elem  #79 (line in Coconut source)
                                if _coconut_match_check_0 and (_coconut_match_temp_21):  #79 (line in Coconut source)
                                    _coconut_match_temp_20 = True  #79 (line in Coconut source)


                        if _coconut_match_check_0 and (_coconut_match_temp_20):  #79 (line in Coconut source)
                            _coconut_match_temp_13 = True  #79 (line in Coconut source)


                if _coconut_match_check_0 and not (tycon is list):  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_12 or _coconut_match_temp_13):  #79 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)

            if _coconut_match_check_0:  #79 (line in Coconut source)

                    if TYPE_CHECKING:  #79 (line in Coconut source)
                        assert tycon is list  #79 (line in Coconut source)
                    return "[" + _show_rep(0, elem) + "]"  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #80 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_sentinel  #80 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_sentinel  #80 (line in Coconut source)
                    d = _coconut_sentinel  #80 (line in Coconut source)
                    tycon = _coconut_sentinel  #80 (line in Coconut source)
                    arg = _coconut_sentinel  #80 (line in Coconut source)
                    res = _coconut_sentinel  #80 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #80 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #80 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_27  #80 (line in Coconut source)
                    _coconut_match_temp_28 = TypeRep  #80 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, _coconut_match_temp_28)):  #80 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_28, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_28)  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                _coconut_match_temp_29 = False  #80 (line in Coconut source)
                _coconut_match_temp_30 = False  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)
                    if not _coconut_match_check_0:  #80 (line in Coconut source)
                        _coconut_match_temp_31 = False  #80 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_sentinel  #80 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_sentinel  #80 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_sentinel  #80 (line in Coconut source)
                        if _coconut_match_temp_26:  #80 (line in Coconut source)
                            if TYPE_CHECKING:  #80 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_25, TypeRep)  #80 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_temp_25  #80 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32  #80 (line in Coconut source)
                            else:  #80 (line in Coconut source)
                                _coconut_match_temp_32 = _coconut_match_temp_25  #80 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_tuple_getitem(_coconut_match_temp_32, _coconut_all_fields)  #80 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_33) >= 2:  #80 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_match_temp_33[0]  #80 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_33[1]  #80 (line in Coconut source)
                                _coconut_match_temp_35 = (_coconut.len(_coconut_match_temp_33) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_32, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_33) <= _coconut.len(_coconut.getattr(_coconut_match_temp_32, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_32, "_coconut_data_defaults", {}) and _coconut_match_temp_33[i] == _coconut.getattr(_coconut_match_temp_32, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_32, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_32, "__match_args__") else _coconut.len(_coconut_match_temp_33) == 2  #80 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_34, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2) and (_coconut_match_temp_35):  #80 (line in Coconut source)
                                    _coconut_match_temp_31 = _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)  #80 (line in Coconut source)
                                    _coconut_match_set_name_arg = _coconut_match_temp_34[0]  #80 (line in Coconut source)
                                    _coconut_match_set_name_res = _coconut_match_temp_34[1]  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)
                        if _coconut_match_check_0:  #80 (line in Coconut source)
                            if _coconut_match_set_name_tycon is not _coconut_sentinel:  #80 (line in Coconut source)
                                tycon = _coconut_match_set_name_tycon  #80 (line in Coconut source)
                            if _coconut_match_set_name_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                                arg = _coconut_match_set_name_arg  #80 (line in Coconut source)
                            if _coconut_match_set_name_res is not _coconut_sentinel:  #80 (line in Coconut source)
                                res = _coconut_match_set_name_res  #80 (line in Coconut source)
                        if _coconut_match_check_0 and (_coconut_match_temp_31):  #80 (line in Coconut source)
                            _coconut_match_temp_29 = True  #80 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #80 (line in Coconut source)
                        if not _coconut_match_temp_26:  #80 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_self_match(TypeRep, _coconut_match_temp_25)  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                        _coconut_match_temp_37 = False  #80 (line in Coconut source)
                        if _coconut_match_check_0:  #80 (line in Coconut source)
                            _coconut_match_check_0 = False  #80 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #80 (line in Coconut source)
                                if _coconut_match_temp_36:  #80 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)

                            if not _coconut_match_check_0:  #80 (line in Coconut source)
                                _coconut_match_temp_38 = False  #80 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_sentinel  #80 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_sentinel  #80 (line in Coconut source)
                                _coconut_match_set_name_res = _coconut_sentinel  #80 (line in Coconut source)
                                if not _coconut_match_temp_36:  #80 (line in Coconut source)
                                    _coconut_match_temp_39 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #80 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_39) is not _coconut.tuple:  #80 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #80 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_39) < 2:  #80 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_39),))  #80 (line in Coconut source)
                                    _coconut_match_temp_40 = _coconut.getattr(_coconut_match_temp_25, _coconut_match_temp_39[0], _coconut_sentinel)  #80 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut.getattr(_coconut_match_temp_25, _coconut_match_temp_39[1], _coconut_sentinel)  #80 (line in Coconut source)
                                    if (_coconut_match_temp_40 is not _coconut_sentinel) and (_coconut_match_temp_41 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_41, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_41) == 2):  #80 (line in Coconut source)
                                        _coconut_match_set_name_tycon = _coconut_match_temp_40  #80 (line in Coconut source)
                                        _coconut_match_temp_38 = _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)  #80 (line in Coconut source)
                                        _coconut_match_set_name_arg = _coconut_match_temp_41[0]  #80 (line in Coconut source)
                                        _coconut_match_set_name_res = _coconut_match_temp_41[1]  #80 (line in Coconut source)
                                        _coconut_match_check_0 = True  #80 (line in Coconut source)
                                if _coconut_match_check_0:  #80 (line in Coconut source)
                                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #80 (line in Coconut source)
                                        tycon = _coconut_match_set_name_tycon  #80 (line in Coconut source)
                                    if _coconut_match_set_name_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                                        arg = _coconut_match_set_name_arg  #80 (line in Coconut source)
                                    if _coconut_match_set_name_res is not _coconut_sentinel:  #80 (line in Coconut source)
                                        res = _coconut_match_set_name_res  #80 (line in Coconut source)
                                if _coconut_match_check_0 and (_coconut_match_temp_38):  #80 (line in Coconut source)
                                    _coconut_match_temp_37 = True  #80 (line in Coconut source)


                        if _coconut_match_check_0 and (_coconut_match_temp_37):  #80 (line in Coconut source)
                            _coconut_match_temp_30 = True  #80 (line in Coconut source)


                if _coconut_match_check_0:  #80 (line in Coconut source)
                    if _coconut_match_set_name_d is not _coconut_sentinel:  #80 (line in Coconut source)
                        d = _coconut_match_set_name_d  #80 (line in Coconut source)
                if _coconut_match_check_0 and not (tycon is _Callable):  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_29 or _coconut_match_temp_30):  #80 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

            if _coconut_match_check_0:  #80 (line in Coconut source)

                    if TYPE_CHECKING:  #80 (line in Coconut source)
                        assert tycon is _Callable  #80 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_sentinel  #83 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_sentinel  #83 (line in Coconut source)
                    tycon = _coconut_sentinel  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1]  #83 (line in Coconut source)
                    _coconut_match_temp_44 = TypeRep  #83 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, _coconut_match_temp_44)):  #83 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                _coconut_match_temp_45 = False  #83 (line in Coconut source)
                _coconut_match_temp_46 = False  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    _coconut_match_check_0 = False  #83 (line in Coconut source)
                    if not _coconut_match_check_0:  #83 (line in Coconut source)
                        _coconut_match_temp_47 = False  #83 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_sentinel  #83 (line in Coconut source)
                        if _coconut_match_temp_43:  #83 (line in Coconut source)
                            if TYPE_CHECKING:  #83 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_42, TypeRep)  #83 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_temp_42  #83 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_temp_48  #83 (line in Coconut source)
                            else:  #83 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_temp_42  #83 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_tuple_getitem(_coconut_match_temp_48, _coconut_all_fields)  #83 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_49) >= 2:  #83 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_match_temp_49[0]  #83 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_temp_49[1]  #83 (line in Coconut source)
                                _coconut_match_temp_51 = (_coconut.len(_coconut_match_temp_49) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_49) <= _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_48, "_coconut_data_defaults", {}) and _coconut_match_temp_49[i] == _coconut.getattr(_coconut_match_temp_48, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_48, "__match_args__") else _coconut.len(_coconut_match_temp_49) == 2  #83 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_50, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_50) == 0) and (_coconut_match_temp_51):  #83 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)  #83 (line in Coconut source)
                                    _coconut_match_check_0 = True  #83 (line in Coconut source)
                        if _coconut_match_check_0:  #83 (line in Coconut source)
                            if _coconut_match_set_name_tycon is not _coconut_sentinel:  #83 (line in Coconut source)
                                tycon = _coconut_match_set_name_tycon  #83 (line in Coconut source)
                        if _coconut_match_check_0 and (_coconut_match_temp_47):  #83 (line in Coconut source)
                            _coconut_match_temp_45 = True  #83 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #83 (line in Coconut source)
                        if not _coconut_match_temp_43:  #83 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_self_match(TypeRep, _coconut_match_temp_42)  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                        _coconut_match_temp_53 = False  #83 (line in Coconut source)
                        if _coconut_match_check_0:  #83 (line in Coconut source)
                            _coconut_match_check_0 = False  #83 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #83 (line in Coconut source)
                                if _coconut_match_temp_52:  #83 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #83 (line in Coconut source)
                                    _coconut_match_check_0 = True  #83 (line in Coconut source)

                            if not _coconut_match_check_0:  #83 (line in Coconut source)
                                _coconut_match_temp_54 = False  #83 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_sentinel  #83 (line in Coconut source)
                                if not _coconut_match_temp_52:  #83 (line in Coconut source)
                                    _coconut_match_temp_55 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #83 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_55) is not _coconut.tuple:  #83 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #83 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_55) < 2:  #83 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_55),))  #83 (line in Coconut source)
                                    _coconut_match_temp_56 = _coconut.getattr(_coconut_match_temp_42, _coconut_match_temp_55[0], _coconut_sentinel)  #83 (line in Coconut source)
                                    _coconut_match_temp_57 = _coconut.getattr(_coconut_match_temp_42, _coconut_match_temp_55[1], _coconut_sentinel)  #83 (line in Coconut source)
                                    if (_coconut_match_temp_56 is not _coconut_sentinel) and (_coconut_match_temp_57 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_57, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 0):  #83 (line in Coconut source)
                                        _coconut_match_set_name_tycon = _coconut_match_temp_56  #83 (line in Coconut source)
                                        _coconut_match_temp_54 = _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)  #83 (line in Coconut source)
                                        _coconut_match_check_0 = True  #83 (line in Coconut source)
                                if _coconut_match_check_0:  #83 (line in Coconut source)
                                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #83 (line in Coconut source)
                                        tycon = _coconut_match_set_name_tycon  #83 (line in Coconut source)
                                if _coconut_match_check_0 and (_coconut_match_temp_54):  #83 (line in Coconut source)
                                    _coconut_match_temp_53 = True  #83 (line in Coconut source)


                        if _coconut_match_check_0 and (_coconut_match_temp_53):  #83 (line in Coconut source)
                            _coconut_match_temp_46 = True  #83 (line in Coconut source)


                if _coconut_match_check_0 and (_coconut_match_temp_45 or _coconut_match_temp_46):  #83 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

            if _coconut_match_check_0:  #83 (line in Coconut source)

                    return _coconut_tail_call_of(_con_name)(tycon)  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_sentinel  #84 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_sentinel  #84 (line in Coconut source)
                    d = _coconut_sentinel  #84 (line in Coconut source)
                    tycon = _coconut_sentinel  #84 (line in Coconut source)
                    args = _coconut_sentinel  #84 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #84 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1]  #84 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_60  #84 (line in Coconut source)
                    _coconut_match_temp_61 = TypeRep  #84 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_58, _coconut_match_temp_61)):  #84 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut.getattr(_coconut_match_temp_61, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_61)  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    _coconut_match_check_0 = False  #84 (line in Coconut source)
                    if not _coconut_match_check_0:  #84 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_sentinel  #84 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_sentinel  #84 (line in Coconut source)
                        if _coconut_match_temp_59:  #84 (line in Coconut source)
                            if TYPE_CHECKING:  #84 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_58, TypeRep)  #84 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut_match_temp_58  #84 (line in Coconut source)
                            else:  #84 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut_tuple_getitem(_coconut_match_temp_58, _coconut_all_fields)  #84 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_62) >= 2:  #84 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_match_temp_62[0]  #84 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_match_temp_62[1]  #84 (line in Coconut source)
                                _coconut_match_temp_63 = (_coconut.len(_coconut_match_temp_62) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_58, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_62) <= _coconut.len(_coconut.getattr(_coconut_match_temp_58, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_58, "_coconut_data_defaults", {}) and _coconut_match_temp_62[i] == _coconut.getattr(_coconut_match_temp_58, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_58, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_58, "__match_args__") else _coconut.len(_coconut_match_temp_62) == 2  #84 (line in Coconut source)
                                if _coconut_match_temp_63:  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)
                        if _coconut_match_check_0:  #84 (line in Coconut source)
                            if _coconut_match_set_name_tycon is not _coconut_sentinel:  #84 (line in Coconut source)
                                tycon = _coconut_match_set_name_tycon  #84 (line in Coconut source)
                            if _coconut_match_set_name_args is not _coconut_sentinel:  #84 (line in Coconut source)
                                args = _coconut_match_set_name_args  #84 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                        if not _coconut_match_temp_59:  #84 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_self_match(TypeRep, _coconut_match_temp_58)  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                        if _coconut_match_check_0:  #84 (line in Coconut source)
                            _coconut_match_check_0 = False  #84 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                                if _coconut_match_temp_64:  #84 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)

                            if not _coconut_match_check_0:  #84 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_sentinel  #84 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_sentinel  #84 (line in Coconut source)
                                if not _coconut_match_temp_64:  #84 (line in Coconut source)
                                    _coconut_match_temp_65 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #84 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_65) is not _coconut.tuple:  #84 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #84 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_65) < 2:  #84 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_65),))  #84 (line in Coconut source)
                                    _coconut_match_temp_66 = _coconut.getattr(_coconut_match_temp_58, _coconut_match_temp_65[0], _coconut_sentinel)  #84 (line in Coconut source)
                                    _coconut_match_temp_67 = _coconut.getattr(_coconut_match_temp_58, _coconut_match_temp_65[1], _coconut_sentinel)  #84 (line in Coconut source)
                                    if (_coconut_match_temp_66 is not _coconut_sentinel) and (_coconut_match_temp_67 is not _coconut_sentinel):  #84 (line in Coconut source)
                                        _coconut_match_set_name_tycon = _coconut_match_temp_66  #84 (line in Coconut source)
                                        _coconut_match_set_name_args = _coconut_match_temp_67  #84 (line in Coconut source)
                                        _coconut_match_check_0 = True  #84 (line in Coconut source)
                                if _coconut_match_check_0:  #84 (line in Coconut source)
                                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #84 (line in Coconut source)
                                        tycon = _coconut_match_set_name_tycon  #84 (line in Coconut source)
                                    if _coconut_match_set_name_args is not _coconut_sentinel:  #84 (line in Coconut source)
                                        args = _coconut_match_set_name_args  #84 (line in Coconut source)




                if _coconut_match_check_0:  #84 (line in Coconut source)
                    if _coconut_match_set_name_d is not _coconut_sentinel:  #84 (line in Coconut source)
                        d = _coconut_match_set_name_d  #84 (line in Coconut source)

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
    @_coconut_mark_as_match  #112 (line in Coconut source)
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
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #113 (line in Coconut source)
            _coconut_match_temp_68 = False  #113 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #113 (line in Coconut source)
            _coconut_match_set_name_params = _coconut_sentinel  #113 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                origin = _coconut_sentinel  #113 (line in Coconut source)
                params = _coconut_sentinel  #113 (line in Coconut source)
                result = _coconut_sentinel  #113 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #113 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #113 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_70, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_70, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_70) == 2):  #113 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_69  #113 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut.isinstance(_coconut_match_temp_70, _coconut.str_like_types)  #113 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_70[0]  #113 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_70[1]  #113 (line in Coconut source)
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
            if _coconut_match_check_1 and (_coconut_match_temp_68):  #113 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _type_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

            if _coconut_match_check_1:  #113 (line in Coconut source)

                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        assert origin is _abc_Callable and (isinstance)(params, list)  #113 (line in Coconut source)
                    return _coconut_tail_call_of(_fun_rep)([typeRep(p) for p in params], typeRep(result))  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs_store)) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #115 (line in Coconut source)
                _coconut_match_temp_71 = False  #115 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_elem = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    origin = _coconut_sentinel  #115 (line in Coconut source)
                    elem = _coconut_sentinel  #115 (line in Coconut source)
                    rest = _coconut_sentinel  #115 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #115 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_73, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) == 2):  #115 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_temp_72  #115 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)  #115 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_73[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_73[1]  #115 (line in Coconut source)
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
                if _coconut_match_check_1 and (_coconut_match_temp_71):  #115 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _type_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

            if _coconut_match_check_1:  #115 (line in Coconut source)

                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        assert origin is tuple and rest is Ellipsis  #115 (line in Coconut source)
                    return _coconut_tail_call_of(TypeRep)(list, (typeRep(elem),))  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #116 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #116 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                origin = _coconut_sentinel  #116 (line in Coconut source)
                args = _coconut_sentinel  #116 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #116 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_74  #116 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_75  #116 (line in Coconut source)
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
                    return _coconut_tail_call_of(TypeRep)(_canonical(origin), tuple(map(typeRep, args)))  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #117 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                tp = _coconut_sentinel  #117 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                if _coconut_match_args[0] is None:  #117 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #117 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_76  #117 (line in Coconut source)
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
                    return _coconut_tail_call_of(TypeRep)(type(None))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #118 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                tp = _coconut_sentinel  #118 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                if _coconut_match_args[0] is None:  #118 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #118 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_77, type):  #118 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_77  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #118 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #118 (line in Coconut source)

            if _coconut_match_check_1:  #118 (line in Coconut source)

                    return _coconut_tail_call_of(TypeRep)(_canonical(tp))  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                tp = _coconut_sentinel  #119 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                if _coconut_match_args[0] is None:  #119 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #119 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_78  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #119 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #119 (line in Coconut source)

            if _coconut_match_check_1:  #119 (line in Coconut source)

                    return _coconut_tail_call_of(TypeRep)(tp)  #119 (line in Coconut source)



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
    for name in getattr(x, "_fields", ()):  #140 (line in Coconut source)
        if hints.get(name) is param:  #141 (line in Coconut source)
            return typeOf(getattr(x, name))  #142 (line in Coconut source)
    return _any  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg_from_fields)  #134 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _first_rep(xs: T.Any) -> TypeRep:  #146 (line in Coconut source)
    if xs:  #146 (line in Coconut source)
        return _coconut_tail_call_of(typeOf)(next(iter(xs)))  #146 (line in Coconut source)
    return _any  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_rep)  #146 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def typeOf(x: T.Any) -> TypeRep:  #149 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_mark_as_match  #152 (line in Coconut source)
    def typeOf(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #149 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #149 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #149 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #149 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #154 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                x = _coconut_sentinel  #154 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, bool):  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #154 (line in Coconut source)
                    x = _coconut_match_set_name_x  #154 (line in Coconut source)

            if _coconut_match_check_2:  #154 (line in Coconut source)

                    return _coconut_tail_call_of(TypeRep)(bool)  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #155 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                x = _coconut_sentinel  #155 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_80):  #155 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                    x = _coconut_match_set_name_x  #155 (line in Coconut source)

            if _coconut_match_check_2:  #155 (line in Coconut source)

                    return _coconut_tail_call_of(TypeRep)(tuple, tuple(map(typeOf, x)))  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #156 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                x = _coconut_sentinel  #156 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, (str, bytes)):  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)

            if _coconut_match_check_2:  #156 (line in Coconut source)

                    return _coconut_tail_call_of(TypeRep)(type(x))  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #157 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_82  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)
            if _coconut_match_check_2 and not (hasattr(x, "_fields") and getattr(type(x), "__parameters__", ())):  #157 (line in Coconut source)
                _coconut_match_check_2 = False  #157 (line in Coconut source)

            if _coconut_match_check_2:  #157 (line in Coconut source)

                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        assert hasattr(x, "_fields") and getattr(type(x), "__parameters__", ())  #157 (line in Coconut source)
                    tycon = _canonical(type(x))  #158 (line in Coconut source)
                    return _coconut_tail_call_of(TypeRep)(tycon, tuple((_arg_from_fields(x, p) for p in tycon.__parameters__)))  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                x = _coconut_sentinel  #160 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_83, _Mapping):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  #160 (line in Coconut source)

            if _coconut_match_check_2:  #160 (line in Coconut source)

                    k, v = next(iter(x.items())) if x else (None, None)  #161 (line in Coconut source)
                    return _coconut_tail_call_of(TypeRep)(dict, (typeOf(k), typeOf(v)) if x else (_any, _any))  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #163 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                x = _coconut_sentinel  #163 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_84, (list, _Set)):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_84  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #163 (line in Coconut source)
                    x = _coconut_match_set_name_x  #163 (line in Coconut source)

            if _coconut_match_check_2:  #163 (line in Coconut source)

                    return _coconut_tail_call_of(TypeRep)(_canonical(type(x)), (_first_rep(x),))  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #164 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                x = _coconut_sentinel  #164 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_85  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #164 (line in Coconut source)
                    x = _coconut_match_set_name_x  #164 (line in Coconut source)
            if _coconut_match_check_2 and not (callable(x) and not isinstance(x, type)):  #164 (line in Coconut source)
                _coconut_match_check_2 = False  #164 (line in Coconut source)

            if _coconut_match_check_2:  #164 (line in Coconut source)

                    if TYPE_CHECKING:  #164 (line in Coconut source)
                        assert callable(x) and not isinstance(x, type)  #164 (line in Coconut source)
                    return _coconut_tail_call_of(_function_rep)(x)  #164 (line in Coconut source)

        if not _coconut_match_check_2:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                x = _coconut_sentinel  #165 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_86  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_2 = True  #165 (line in Coconut source)
            if _coconut_match_check_2:  #165 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #165 (line in Coconut source)
                    x = _coconut_match_set_name_x  #165 (line in Coconut source)

            if _coconut_match_check_2:  #165 (line in Coconut source)

                    return _coconut_tail_call_of(TypeRep)(_canonical(type(x)))  #165 (line in Coconut source)



        if _coconut_match_check_2 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOf:', _coconut_match_args)  #149 (line in Coconut source)




@_coconut_tco  #168 (line in Coconut source)
def _function_rep(func: T.Any) -> TypeRep:  #168 (line in Coconut source)
    """A function's type, from its annotations (Any where it has none)."""  #169 (line in Coconut source)
    import inspect as _inspect  #170 (line in Coconut source)
    try:  #171 (line in Coconut source)
        hints = T.get_type_hints(func)  #172 (line in Coconut source)
        params = _inspect.signature(func).parameters  #173 (line in Coconut source)
    except Exception:  #174 (line in Coconut source)
        return _coconut_tail_call_of(TypeRep)(_Callable, (_any, _any))  #175 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)([typeRep(hints[p]) if p in hints else _any for p in params] or [TypeRep(type(None)),], typeRep(hints["return"]) if "return" in hints else _any)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_rep)  #168 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    def _matches(have: TypeRep, want: TypeRep) -> bool:  #182 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #182 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #182 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(have: TypeRep, want: TypeRep) -> None:  #182 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep):  #182 (line in Coconut source)
            if _coconut.isinstance(want, TypeRep):  #182 (line in Coconut source)
                pass  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(want)  #182 (line in Coconut source)
        else:  #182 (line in Coconut source)
            _coconut.match_must_be_total(have)  #182 (line in Coconut source)

else:  #182 (line in Coconut source)
    @_coconut_mark_as_match  #182 (line in Coconut source)
    def _matches(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #182 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #182 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #182 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #182 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #182 (line in Coconut source)
        if not _coconut_match_check_3:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_sentinel  #185 (line in Coconut source)
                have_con = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 2:  #185 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_temp_89 = TypeRep  #185 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_87, _coconut_match_temp_89)):  #185 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut.getattr(_coconut_match_temp_89, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_89)  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                _coconut_match_check_3 = False  #185 (line in Coconut source)
                if not _coconut_match_check_3:  #185 (line in Coconut source)
                    _coconut_match_set_name_have_con = _coconut_sentinel  #185 (line in Coconut source)
                    if _coconut_match_temp_88:  #185 (line in Coconut source)
                        if TYPE_CHECKING:  #185 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_87, TypeRep)  #185 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut_match_temp_87  #185 (line in Coconut source)
                        else:  #185 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut_tuple_getitem(_coconut_match_temp_87, _coconut_all_fields)  #185 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_90) >= 2:  #185 (line in Coconut source)
                            _coconut_match_set_name_have_con = _coconut_match_temp_90[0]  #185 (line in Coconut source)
                            _coconut_match_temp_91 = (_coconut.len(_coconut_match_temp_90) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_87, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_90) <= _coconut.len(_coconut.getattr(_coconut_match_temp_87, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_87, "_coconut_data_defaults", {}) and _coconut_match_temp_90[i] == _coconut.getattr(_coconut_match_temp_87, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_87, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_87, "__match_args__") else _coconut.len(_coconut_match_temp_90) == 2  #185 (line in Coconut source)
                            if _coconut_match_temp_91:  #185 (line in Coconut source)
                                _coconut_match_check_3 = True  #185 (line in Coconut source)
                    if _coconut_match_check_3:  #185 (line in Coconut source)
                        if _coconut_match_set_name_have_con is not _coconut_sentinel:  #185 (line in Coconut source)
                            have_con = _coconut_match_set_name_have_con  #185 (line in Coconut source)

                if not _coconut_match_check_3 and not TYPE_CHECKING:  #185 (line in Coconut source)
                    if not _coconut_match_temp_88:  #185 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_self_match(TypeRep, _coconut_match_temp_87)  #185 (line in Coconut source)
                        _coconut_match_check_3 = True  #185 (line in Coconut source)
                    if _coconut_match_check_3:  #185 (line in Coconut source)
                        _coconut_match_check_3 = False  #185 (line in Coconut source)
                        if not _coconut_match_check_3 and not TYPE_CHECKING:  #185 (line in Coconut source)
                            if _coconut_match_temp_92:  #185 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #185 (line in Coconut source)
                                _coconut_match_check_3 = True  #185 (line in Coconut source)

                        if not _coconut_match_check_3:  #185 (line in Coconut source)
                            _coconut_match_set_name_have_con = _coconut_sentinel  #185 (line in Coconut source)
                            if not _coconut_match_temp_92:  #185 (line in Coconut source)
                                _coconut_match_temp_93 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #185 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_93) is not _coconut.tuple:  #185 (line in Coconut source)
                                    raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #185 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_93) < 2:  #185 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_93),))  #185 (line in Coconut source)
                                _coconut_match_temp_94 = _coconut.getattr(_coconut_match_temp_87, _coconut_match_temp_93[0], _coconut_sentinel)  #185 (line in Coconut source)
                                _coconut_match_temp_95 = _coconut.getattr(_coconut_match_temp_87, _coconut_match_temp_93[1], _coconut_sentinel)  #185 (line in Coconut source)
                                if (_coconut_match_temp_94 is not _coconut_sentinel) and (_coconut_match_temp_95 is not _coconut_sentinel):  #185 (line in Coconut source)
                                    _coconut_match_set_name_have_con = _coconut_match_temp_94  #185 (line in Coconut source)
                                    _coconut_match_check_3 = True  #185 (line in Coconut source)
                            if _coconut_match_check_3:  #185 (line in Coconut source)
                                if _coconut_match_set_name_have_con is not _coconut_sentinel:  #185 (line in Coconut source)
                                    have_con = _coconut_match_set_name_have_con  #185 (line in Coconut source)




            if _coconut_match_check_3 and not (have_con is T.Any):  #185 (line in Coconut source)
                _coconut_match_check_3 = False  #185 (line in Coconut source)

            if _coconut_match_check_3:  #185 (line in Coconut source)

                    if TYPE_CHECKING:  #185 (line in Coconut source)
                        assert have_con is T.Any  #185 (line in Coconut source)
                    return True  #185 (line in Coconut source)

        if not _coconut_match_check_3:  #186 (line in Coconut source)
            if not TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut_match_args_len == 2)  #186 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
                if TYPE_CHECKING:  #186 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_sentinel  #186 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_sentinel  #186 (line in Coconut source)
                    want_con = _coconut_sentinel  #186 (line in Coconut source)
                if _coconut_match_args_len == 2:  #186 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[1]  #186 (line in Coconut source)
                    _coconut_match_temp_98 = TypeRep  #186 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_96, _coconut_match_temp_98)):  #186 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut.getattr(_coconut_match_temp_98, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_98)  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_3 = True  #186 (line in Coconut source)
                if _coconut_match_check_3:  #186 (line in Coconut source)
                    _coconut_match_check_3 = False  #186 (line in Coconut source)
                    if not _coconut_match_check_3:  #186 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_sentinel  #186 (line in Coconut source)
                        if _coconut_match_temp_97:  #186 (line in Coconut source)
                            if TYPE_CHECKING:  #186 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_96, TypeRep)  #186 (line in Coconut source)
                                _coconut_match_temp_99 = _coconut_match_temp_96  #186 (line in Coconut source)
                            else:  #186 (line in Coconut source)
                                _coconut_match_temp_99 = _coconut_tuple_getitem(_coconut_match_temp_96, _coconut_all_fields)  #186 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_99) >= 2:  #186 (line in Coconut source)
                                _coconut_match_set_name_want_con = _coconut_match_temp_99[0]  #186 (line in Coconut source)
                                _coconut_match_temp_100 = (_coconut.len(_coconut_match_temp_99) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_99) <= _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_96, "_coconut_data_defaults", {}) and _coconut_match_temp_99[i] == _coconut.getattr(_coconut_match_temp_96, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_96, "__match_args__") else _coconut.len(_coconut_match_temp_99) == 2  #186 (line in Coconut source)
                                if _coconut_match_temp_100:  #186 (line in Coconut source)
                                    _coconut_match_check_3 = True  #186 (line in Coconut source)
                        if _coconut_match_check_3:  #186 (line in Coconut source)
                            if _coconut_match_set_name_want_con is not _coconut_sentinel:  #186 (line in Coconut source)
                                want_con = _coconut_match_set_name_want_con  #186 (line in Coconut source)

                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #186 (line in Coconut source)
                        if not _coconut_match_temp_97:  #186 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_self_match(TypeRep, _coconut_match_temp_96)  #186 (line in Coconut source)
                            _coconut_match_check_3 = True  #186 (line in Coconut source)
                        if _coconut_match_check_3:  #186 (line in Coconut source)
                            _coconut_match_check_3 = False  #186 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #186 (line in Coconut source)
                                if _coconut_match_temp_101:  #186 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #186 (line in Coconut source)
                                    _coconut_match_check_3 = True  #186 (line in Coconut source)

                            if not _coconut_match_check_3:  #186 (line in Coconut source)
                                _coconut_match_set_name_want_con = _coconut_sentinel  #186 (line in Coconut source)
                                if not _coconut_match_temp_101:  #186 (line in Coconut source)
                                    _coconut_match_temp_102 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #186 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_102) is not _coconut.tuple:  #186 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #186 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_102) < 2:  #186 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_102),))  #186 (line in Coconut source)
                                    _coconut_match_temp_103 = _coconut.getattr(_coconut_match_temp_96, _coconut_match_temp_102[0], _coconut_sentinel)  #186 (line in Coconut source)
                                    _coconut_match_temp_104 = _coconut.getattr(_coconut_match_temp_96, _coconut_match_temp_102[1], _coconut_sentinel)  #186 (line in Coconut source)
                                    if (_coconut_match_temp_103 is not _coconut_sentinel) and (_coconut_match_temp_104 is not _coconut_sentinel):  #186 (line in Coconut source)
                                        _coconut_match_set_name_want_con = _coconut_match_temp_103  #186 (line in Coconut source)
                                        _coconut_match_check_3 = True  #186 (line in Coconut source)
                                if _coconut_match_check_3:  #186 (line in Coconut source)
                                    if _coconut_match_set_name_want_con is not _coconut_sentinel:  #186 (line in Coconut source)
                                        want_con = _coconut_match_set_name_want_con  #186 (line in Coconut source)




                if _coconut_match_check_3 and not (want_con is T.Any or (isinstance)(want_con, T.TypeVar)):  #186 (line in Coconut source)
                    _coconut_match_check_3 = False  #186 (line in Coconut source)

            if _coconut_match_check_3:  #186 (line in Coconut source)

                    if TYPE_CHECKING:  #186 (line in Coconut source)
                        assert want_con is T.Any or (isinstance)(want_con, T.TypeVar)  #186 (line in Coconut source)
                    return True  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)) and (_coconut.isinstance(_coconut_match_args[1], TypeRep)):  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
                if TYPE_CHECKING:  #187 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #187 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_sentinel  #187 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_sentinel  #187 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_sentinel  #187 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_sentinel  #187 (line in Coconut source)
                    have_con = _coconut_sentinel  #187 (line in Coconut source)
                    have_args = _coconut_sentinel  #187 (line in Coconut source)
                    want_con = _coconut_sentinel  #187 (line in Coconut source)
                    want_args = _coconut_sentinel  #187 (line in Coconut source)
                if _coconut_match_args_len == 2:  #187 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[0]  #187 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[1]  #187 (line in Coconut source)
                    _coconut_match_temp_109 = TypeRep  #187 (line in Coconut source)
                    _coconut_match_temp_110 = TypeRep  #187 (line in Coconut source)
                    if ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_105, _coconut_match_temp_109))) and ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_106, _coconut_match_temp_110))):  #187 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut.getattr(_coconut_match_temp_109, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_109)  #187 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_110, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_110)  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
                if _coconut_match_check_3:  #187 (line in Coconut source)
                    _coconut_match_check_3 = False  #187 (line in Coconut source)
                    if not _coconut_match_check_3:  #187 (line in Coconut source)
                        _coconut_match_set_name_have_con = _coconut_sentinel  #187 (line in Coconut source)
                        _coconut_match_set_name_have_args = _coconut_sentinel  #187 (line in Coconut source)
                        if _coconut_match_temp_107:  #187 (line in Coconut source)
                            if TYPE_CHECKING:  #187 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_105, TypeRep)  #187 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut_match_temp_105  #187 (line in Coconut source)
                            else:  #187 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut_tuple_getitem(_coconut_match_temp_105, _coconut_all_fields)  #187 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_111) >= 2:  #187 (line in Coconut source)
                                _coconut_match_set_name_have_con = _coconut_match_temp_111[0]  #187 (line in Coconut source)
                                _coconut_match_set_name_have_args = _coconut_match_temp_111[1]  #187 (line in Coconut source)
                                _coconut_match_temp_112 = (_coconut.len(_coconut_match_temp_111) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_111) <= _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {}) and _coconut_match_temp_111[i] == _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_105, "__match_args__") else _coconut.len(_coconut_match_temp_111) == 2  #187 (line in Coconut source)
                                if _coconut_match_temp_112:  #187 (line in Coconut source)
                                    _coconut_match_check_3 = True  #187 (line in Coconut source)
                        if _coconut_match_check_3:  #187 (line in Coconut source)
                            if _coconut_match_set_name_have_con is not _coconut_sentinel:  #187 (line in Coconut source)
                                have_con = _coconut_match_set_name_have_con  #187 (line in Coconut source)
                            if _coconut_match_set_name_have_args is not _coconut_sentinel:  #187 (line in Coconut source)
                                have_args = _coconut_match_set_name_have_args  #187 (line in Coconut source)

                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #187 (line in Coconut source)
                        if not _coconut_match_temp_107:  #187 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut_self_match(TypeRep, _coconut_match_temp_105)  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
                        if _coconut_match_check_3:  #187 (line in Coconut source)
                            _coconut_match_check_3 = False  #187 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #187 (line in Coconut source)
                                if _coconut_match_temp_113:  #187 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #187 (line in Coconut source)
                                    _coconut_match_check_3 = True  #187 (line in Coconut source)

                            if not _coconut_match_check_3:  #187 (line in Coconut source)
                                _coconut_match_set_name_have_con = _coconut_sentinel  #187 (line in Coconut source)
                                _coconut_match_set_name_have_args = _coconut_sentinel  #187 (line in Coconut source)
                                if not _coconut_match_temp_113:  #187 (line in Coconut source)
                                    _coconut_match_temp_114 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #187 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_114) is not _coconut.tuple:  #187 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #187 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_114) < 2:  #187 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_114),))  #187 (line in Coconut source)
                                    _coconut_match_temp_115 = _coconut.getattr(_coconut_match_temp_105, _coconut_match_temp_114[0], _coconut_sentinel)  #187 (line in Coconut source)
                                    _coconut_match_temp_116 = _coconut.getattr(_coconut_match_temp_105, _coconut_match_temp_114[1], _coconut_sentinel)  #187 (line in Coconut source)
                                    if (_coconut_match_temp_115 is not _coconut_sentinel) and (_coconut_match_temp_116 is not _coconut_sentinel):  #187 (line in Coconut source)
                                        _coconut_match_set_name_have_con = _coconut_match_temp_115  #187 (line in Coconut source)
                                        _coconut_match_set_name_have_args = _coconut_match_temp_116  #187 (line in Coconut source)
                                        _coconut_match_check_3 = True  #187 (line in Coconut source)
                                if _coconut_match_check_3:  #187 (line in Coconut source)
                                    if _coconut_match_set_name_have_con is not _coconut_sentinel:  #187 (line in Coconut source)
                                        have_con = _coconut_match_set_name_have_con  #187 (line in Coconut source)
                                    if _coconut_match_set_name_have_args is not _coconut_sentinel:  #187 (line in Coconut source)
                                        have_args = _coconut_match_set_name_have_args  #187 (line in Coconut source)




                if _coconut_match_check_3:  #187 (line in Coconut source)
                    _coconut_match_check_3 = False  #187 (line in Coconut source)
                    if not _coconut_match_check_3:  #187 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_sentinel  #187 (line in Coconut source)
                        _coconut_match_set_name_want_args = _coconut_sentinel  #187 (line in Coconut source)
                        if _coconut_match_temp_108:  #187 (line in Coconut source)
                            if TYPE_CHECKING:  #187 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_106, TypeRep)  #187 (line in Coconut source)
                                _coconut_match_temp_117 = _coconut_match_temp_106  #187 (line in Coconut source)
                            else:  #187 (line in Coconut source)
                                _coconut_match_temp_117 = _coconut_tuple_getitem(_coconut_match_temp_106, _coconut_all_fields)  #187 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_117) >= 2:  #187 (line in Coconut source)
                                _coconut_match_set_name_want_con = _coconut_match_temp_117[0]  #187 (line in Coconut source)
                                _coconut_match_set_name_want_args = _coconut_match_temp_117[1]  #187 (line in Coconut source)
                                _coconut_match_temp_118 = (_coconut.len(_coconut_match_temp_117) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_106, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_117) <= _coconut.len(_coconut.getattr(_coconut_match_temp_106, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_106, "_coconut_data_defaults", {}) and _coconut_match_temp_117[i] == _coconut.getattr(_coconut_match_temp_106, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_106, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_106, "__match_args__") else _coconut.len(_coconut_match_temp_117) == 2  #187 (line in Coconut source)
                                if _coconut_match_temp_118:  #187 (line in Coconut source)
                                    _coconut_match_check_3 = True  #187 (line in Coconut source)
                        if _coconut_match_check_3:  #187 (line in Coconut source)
                            if _coconut_match_set_name_want_con is not _coconut_sentinel:  #187 (line in Coconut source)
                                want_con = _coconut_match_set_name_want_con  #187 (line in Coconut source)
                            if _coconut_match_set_name_want_args is not _coconut_sentinel:  #187 (line in Coconut source)
                                want_args = _coconut_match_set_name_want_args  #187 (line in Coconut source)

                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #187 (line in Coconut source)
                        if not _coconut_match_temp_108:  #187 (line in Coconut source)
                            _coconut_match_temp_119 = _coconut_self_match(TypeRep, _coconut_match_temp_106)  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
                        if _coconut_match_check_3:  #187 (line in Coconut source)
                            _coconut_match_check_3 = False  #187 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #187 (line in Coconut source)
                                if _coconut_match_temp_119:  #187 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #187 (line in Coconut source)
                                    _coconut_match_check_3 = True  #187 (line in Coconut source)

                            if not _coconut_match_check_3:  #187 (line in Coconut source)
                                _coconut_match_set_name_want_con = _coconut_sentinel  #187 (line in Coconut source)
                                _coconut_match_set_name_want_args = _coconut_sentinel  #187 (line in Coconut source)
                                if not _coconut_match_temp_119:  #187 (line in Coconut source)
                                    _coconut_match_temp_120 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #187 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_120) is not _coconut.tuple:  #187 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #187 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_120) < 2:  #187 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_120),))  #187 (line in Coconut source)
                                    _coconut_match_temp_121 = _coconut.getattr(_coconut_match_temp_106, _coconut_match_temp_120[0], _coconut_sentinel)  #187 (line in Coconut source)
                                    _coconut_match_temp_122 = _coconut.getattr(_coconut_match_temp_106, _coconut_match_temp_120[1], _coconut_sentinel)  #187 (line in Coconut source)
                                    if (_coconut_match_temp_121 is not _coconut_sentinel) and (_coconut_match_temp_122 is not _coconut_sentinel):  #187 (line in Coconut source)
                                        _coconut_match_set_name_want_con = _coconut_match_temp_121  #187 (line in Coconut source)
                                        _coconut_match_set_name_want_args = _coconut_match_temp_122  #187 (line in Coconut source)
                                        _coconut_match_check_3 = True  #187 (line in Coconut source)
                                if _coconut_match_check_3:  #187 (line in Coconut source)
                                    if _coconut_match_set_name_want_con is not _coconut_sentinel:  #187 (line in Coconut source)
                                        want_con = _coconut_match_set_name_want_con  #187 (line in Coconut source)
                                    if _coconut_match_set_name_want_args is not _coconut_sentinel:  #187 (line in Coconut source)
                                        want_args = _coconut_match_set_name_want_args  #187 (line in Coconut source)





            if _coconut_match_check_3:  #187 (line in Coconut source)

                    return have_con == want_con and (not want_args or len(have_args) == len(want_args) and all((_matches(h, w) for h, w in zip(have_args, want_args))))  #188 (line in Coconut source)



        if _coconut_match_check_3 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matches:', _coconut_match_args)  #182 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def cast(tp: T.Any, x: T.Any) -> Maybe:  #194 (line in Coconut source)
    """
    cast :: forall a b. (Typeable a, Typeable b) => a -> Maybe b
    -- Just(x) if x has type tp, else Nothing; e.g. cast(int, 1) == Just(1)
    --  and cast(str, 1) == Nothing
    """  #199 (line in Coconut source)
    if _matches(typeOf(x), typeRep(tp)):  #200 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #200 (line in Coconut source)
    return nothing  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cast)  #194 (line in Coconut source)


class Refl(_coconut.collections.namedtuple("Refl", ())):  #203 (line in Coconut source)
    """
    data a :~: b where Refl :: a :~: a
    -- the evidence eqT gives that two types are the same
    """  #207 (line in Coconut source)


    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ()  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def eqT(a: T.Any, b: T.Any) -> Maybe:  #210 (line in Coconut source)
    """
    eqT :: forall a b. (Typeable a, Typeable b) => Maybe (a :~: b)
    -- Just(Refl()) if a and b are the same type
    """  #214 (line in Coconut source)
    if typeRep(a) == typeRep(b):  #215 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #215 (line in Coconut source)
    return nothing  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqT)  #210 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def _tycon_name(rep: TypeRep) -> str:  #218 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #218 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(rep: TypeRep) -> None:  #218 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #218 (line in Coconut source)
            pass  #218 (line in Coconut source)
        else:  #218 (line in Coconut source)
            _coconut.match_must_be_total(rep)  #218 (line in Coconut source)

else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_mark_as_match  #219 (line in Coconut source)
    def _tycon_name(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #218 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #218 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #218 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #218 (line in Coconut source)
        if not _coconut_match_check_4:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_sentinel  #220 (line in Coconut source)
                tycon = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_temp_125 = TypeRep  #220 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_123, _coconut_match_temp_125)):  #220 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut.getattr(_coconut_match_temp_125, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_125, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_125)  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_4 = True  #220 (line in Coconut source)
            if _coconut_match_check_4:  #220 (line in Coconut source)
                _coconut_match_check_4 = False  #220 (line in Coconut source)
                if not _coconut_match_check_4:  #220 (line in Coconut source)
                    _coconut_match_set_name_tycon = _coconut_sentinel  #220 (line in Coconut source)
                    if _coconut_match_temp_124:  #220 (line in Coconut source)
                        if TYPE_CHECKING:  #220 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_123, TypeRep)  #220 (line in Coconut source)
                            _coconut_match_temp_126 = _coconut_match_temp_123  #220 (line in Coconut source)
                        else:  #220 (line in Coconut source)
                            _coconut_match_temp_126 = _coconut_tuple_getitem(_coconut_match_temp_123, _coconut_all_fields)  #220 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_126) >= 2:  #220 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_126[0]  #220 (line in Coconut source)
                            _coconut_match_temp_127 = (_coconut.len(_coconut_match_temp_126) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_123, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_126) <= _coconut.len(_coconut.getattr(_coconut_match_temp_123, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_123, "_coconut_data_defaults", {}) and _coconut_match_temp_126[i] == _coconut.getattr(_coconut_match_temp_123, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_123, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_123, "__match_args__") else _coconut.len(_coconut_match_temp_126) == 2  #220 (line in Coconut source)
                            if _coconut_match_temp_127:  #220 (line in Coconut source)
                                _coconut_match_check_4 = True  #220 (line in Coconut source)
                    if _coconut_match_check_4:  #220 (line in Coconut source)
                        if _coconut_match_set_name_tycon is not _coconut_sentinel:  #220 (line in Coconut source)
                            tycon = _coconut_match_set_name_tycon  #220 (line in Coconut source)

                if not _coconut_match_check_4 and not TYPE_CHECKING:  #220 (line in Coconut source)
                    if not _coconut_match_temp_124:  #220 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_self_match(TypeRep, _coconut_match_temp_123)  #220 (line in Coconut source)
                        _coconut_match_check_4 = True  #220 (line in Coconut source)
                    if _coconut_match_check_4:  #220 (line in Coconut source)
                        _coconut_match_check_4 = False  #220 (line in Coconut source)
                        if not _coconut_match_check_4 and not TYPE_CHECKING:  #220 (line in Coconut source)
                            if _coconut_match_temp_128:  #220 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #220 (line in Coconut source)
                                _coconut_match_check_4 = True  #220 (line in Coconut source)

                        if not _coconut_match_check_4:  #220 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_sentinel  #220 (line in Coconut source)
                            if not _coconut_match_temp_128:  #220 (line in Coconut source)
                                _coconut_match_temp_129 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #220 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_129) is not _coconut.tuple:  #220 (line in Coconut source)
                                    raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #220 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_129) < 2:  #220 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_129),))  #220 (line in Coconut source)
                                _coconut_match_temp_130 = _coconut.getattr(_coconut_match_temp_123, _coconut_match_temp_129[0], _coconut_sentinel)  #220 (line in Coconut source)
                                _coconut_match_temp_131 = _coconut.getattr(_coconut_match_temp_123, _coconut_match_temp_129[1], _coconut_sentinel)  #220 (line in Coconut source)
                                if (_coconut_match_temp_130 is not _coconut_sentinel) and (_coconut_match_temp_131 is not _coconut_sentinel):  #220 (line in Coconut source)
                                    _coconut_match_set_name_tycon = _coconut_match_temp_130  #220 (line in Coconut source)
                                    _coconut_match_check_4 = True  #220 (line in Coconut source)
                            if _coconut_match_check_4:  #220 (line in Coconut source)
                                if _coconut_match_set_name_tycon is not _coconut_sentinel:  #220 (line in Coconut source)
                                    tycon = _coconut_match_set_name_tycon  #220 (line in Coconut source)




            if _coconut_match_check_4 and not (tycon is list):  #220 (line in Coconut source)
                _coconut_match_check_4 = False  #220 (line in Coconut source)

            if _coconut_match_check_4:  #220 (line in Coconut source)

                    if TYPE_CHECKING:  #220 (line in Coconut source)
                        assert tycon is list  #220 (line in Coconut source)
                    return "[]"  #220 (line in Coconut source)

        if not _coconut_match_check_4:  #221 (line in Coconut source)
            if not TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_match_args_len == 1)  #221 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #221 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
                if TYPE_CHECKING:  #221 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_sentinel  #221 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_sentinel  #221 (line in Coconut source)
                    tycon = _coconut_sentinel  #221 (line in Coconut source)
                    args = _coconut_sentinel  #221 (line in Coconut source)
                if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_args[0]  #221 (line in Coconut source)
                    _coconut_match_temp_134 = TypeRep  #221 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_132, _coconut_match_temp_134)):  #221 (line in Coconut source)
                        _coconut_match_temp_133 = _coconut.getattr(_coconut_match_temp_134, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_134, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_134)  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_4 = True  #221 (line in Coconut source)
                if _coconut_match_check_4:  #221 (line in Coconut source)
                    _coconut_match_check_4 = False  #221 (line in Coconut source)
                    if not _coconut_match_check_4:  #221 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_sentinel  #221 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_sentinel  #221 (line in Coconut source)
                        if _coconut_match_temp_133:  #221 (line in Coconut source)
                            if TYPE_CHECKING:  #221 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_132, TypeRep)  #221 (line in Coconut source)
                                _coconut_match_temp_135 = _coconut_match_temp_132  #221 (line in Coconut source)
                            else:  #221 (line in Coconut source)
                                _coconut_match_temp_135 = _coconut_tuple_getitem(_coconut_match_temp_132, _coconut_all_fields)  #221 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_135) >= 2:  #221 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_match_temp_135[0]  #221 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_match_temp_135[1]  #221 (line in Coconut source)
                                _coconut_match_temp_136 = (_coconut.len(_coconut_match_temp_135) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_132, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_135) <= _coconut.len(_coconut.getattr(_coconut_match_temp_132, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_132, "_coconut_data_defaults", {}) and _coconut_match_temp_135[i] == _coconut.getattr(_coconut_match_temp_132, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_132, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_132, "__match_args__") else _coconut.len(_coconut_match_temp_135) == 2  #221 (line in Coconut source)
                                if _coconut_match_temp_136:  #221 (line in Coconut source)
                                    _coconut_match_check_4 = True  #221 (line in Coconut source)
                        if _coconut_match_check_4:  #221 (line in Coconut source)
                            if _coconut_match_set_name_tycon is not _coconut_sentinel:  #221 (line in Coconut source)
                                tycon = _coconut_match_set_name_tycon  #221 (line in Coconut source)
                            if _coconut_match_set_name_args is not _coconut_sentinel:  #221 (line in Coconut source)
                                args = _coconut_match_set_name_args  #221 (line in Coconut source)

                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #221 (line in Coconut source)
                        if not _coconut_match_temp_133:  #221 (line in Coconut source)
                            _coconut_match_temp_137 = _coconut_self_match(TypeRep, _coconut_match_temp_132)  #221 (line in Coconut source)
                            _coconut_match_check_4 = True  #221 (line in Coconut source)
                        if _coconut_match_check_4:  #221 (line in Coconut source)
                            _coconut_match_check_4 = False  #221 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #221 (line in Coconut source)
                                if _coconut_match_temp_137:  #221 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #221 (line in Coconut source)
                                    _coconut_match_check_4 = True  #221 (line in Coconut source)

                            if not _coconut_match_check_4:  #221 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_sentinel  #221 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_sentinel  #221 (line in Coconut source)
                                if not _coconut_match_temp_137:  #221 (line in Coconut source)
                                    _coconut_match_temp_138 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #221 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_138) is not _coconut.tuple:  #221 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #221 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_138) < 2:  #221 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_138),))  #221 (line in Coconut source)
                                    _coconut_match_temp_139 = _coconut.getattr(_coconut_match_temp_132, _coconut_match_temp_138[0], _coconut_sentinel)  #221 (line in Coconut source)
                                    _coconut_match_temp_140 = _coconut.getattr(_coconut_match_temp_132, _coconut_match_temp_138[1], _coconut_sentinel)  #221 (line in Coconut source)
                                    if (_coconut_match_temp_139 is not _coconut_sentinel) and (_coconut_match_temp_140 is not _coconut_sentinel):  #221 (line in Coconut source)
                                        _coconut_match_set_name_tycon = _coconut_match_temp_139  #221 (line in Coconut source)
                                        _coconut_match_set_name_args = _coconut_match_temp_140  #221 (line in Coconut source)
                                        _coconut_match_check_4 = True  #221 (line in Coconut source)
                                if _coconut_match_check_4:  #221 (line in Coconut source)
                                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #221 (line in Coconut source)
                                        tycon = _coconut_match_set_name_tycon  #221 (line in Coconut source)
                                    if _coconut_match_set_name_args is not _coconut_sentinel:  #221 (line in Coconut source)
                                        args = _coconut_match_set_name_args  #221 (line in Coconut source)




                if _coconut_match_check_4 and not (tycon is tuple):  #221 (line in Coconut source)
                    _coconut_match_check_4 = False  #221 (line in Coconut source)

            if _coconut_match_check_4:  #221 (line in Coconut source)

                    if TYPE_CHECKING:  #221 (line in Coconut source)
                        assert tycon is tuple  #221 (line in Coconut source)
                    return "(" + "," * max(len(args) - 1, 0) + ")"  #221 (line in Coconut source)

        if not _coconut_match_check_4:  #222 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
                if TYPE_CHECKING:  #222 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #222 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_sentinel  #222 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut_sentinel  #222 (line in Coconut source)
                    tycon = _coconut_sentinel  #222 (line in Coconut source)
                if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_args[0]  #222 (line in Coconut source)
                    _coconut_match_temp_143 = TypeRep  #222 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_141, _coconut_match_temp_143)):  #222 (line in Coconut source)
                        _coconut_match_temp_142 = _coconut.getattr(_coconut_match_temp_143, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_143)  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_4 = True  #222 (line in Coconut source)
                if _coconut_match_check_4:  #222 (line in Coconut source)
                    _coconut_match_check_4 = False  #222 (line in Coconut source)
                    if not _coconut_match_check_4:  #222 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_sentinel  #222 (line in Coconut source)
                        if _coconut_match_temp_142:  #222 (line in Coconut source)
                            if TYPE_CHECKING:  #222 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_141, TypeRep)  #222 (line in Coconut source)
                                _coconut_match_temp_144 = _coconut_match_temp_141  #222 (line in Coconut source)
                            else:  #222 (line in Coconut source)
                                _coconut_match_temp_144 = _coconut_tuple_getitem(_coconut_match_temp_141, _coconut_all_fields)  #222 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_144) >= 2:  #222 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_match_temp_144[0]  #222 (line in Coconut source)
                                _coconut_match_temp_145 = (_coconut.len(_coconut_match_temp_144) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_141, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_144) <= _coconut.len(_coconut.getattr(_coconut_match_temp_141, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_141, "_coconut_data_defaults", {}) and _coconut_match_temp_144[i] == _coconut.getattr(_coconut_match_temp_141, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_141, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_141, "__match_args__") else _coconut.len(_coconut_match_temp_144) == 2  #222 (line in Coconut source)
                                if _coconut_match_temp_145:  #222 (line in Coconut source)
                                    _coconut_match_check_4 = True  #222 (line in Coconut source)
                        if _coconut_match_check_4:  #222 (line in Coconut source)
                            if _coconut_match_set_name_tycon is not _coconut_sentinel:  #222 (line in Coconut source)
                                tycon = _coconut_match_set_name_tycon  #222 (line in Coconut source)

                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #222 (line in Coconut source)
                        if not _coconut_match_temp_142:  #222 (line in Coconut source)
                            _coconut_match_temp_146 = _coconut_self_match(TypeRep, _coconut_match_temp_141)  #222 (line in Coconut source)
                            _coconut_match_check_4 = True  #222 (line in Coconut source)
                        if _coconut_match_check_4:  #222 (line in Coconut source)
                            _coconut_match_check_4 = False  #222 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #222 (line in Coconut source)
                                if _coconut_match_temp_146:  #222 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #222 (line in Coconut source)
                                    _coconut_match_check_4 = True  #222 (line in Coconut source)

                            if not _coconut_match_check_4:  #222 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_sentinel  #222 (line in Coconut source)
                                if not _coconut_match_temp_146:  #222 (line in Coconut source)
                                    _coconut_match_temp_147 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #222 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_147) is not _coconut.tuple:  #222 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #222 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_147) < 2:  #222 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_147),))  #222 (line in Coconut source)
                                    _coconut_match_temp_148 = _coconut.getattr(_coconut_match_temp_141, _coconut_match_temp_147[0], _coconut_sentinel)  #222 (line in Coconut source)
                                    _coconut_match_temp_149 = _coconut.getattr(_coconut_match_temp_141, _coconut_match_temp_147[1], _coconut_sentinel)  #222 (line in Coconut source)
                                    if (_coconut_match_temp_148 is not _coconut_sentinel) and (_coconut_match_temp_149 is not _coconut_sentinel):  #222 (line in Coconut source)
                                        _coconut_match_set_name_tycon = _coconut_match_temp_148  #222 (line in Coconut source)
                                        _coconut_match_check_4 = True  #222 (line in Coconut source)
                                if _coconut_match_check_4:  #222 (line in Coconut source)
                                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #222 (line in Coconut source)
                                        tycon = _coconut_match_set_name_tycon  #222 (line in Coconut source)




                if _coconut_match_check_4 and not (tycon is _Callable):  #222 (line in Coconut source)
                    _coconut_match_check_4 = False  #222 (line in Coconut source)

            if _coconut_match_check_4:  #222 (line in Coconut source)

                    if TYPE_CHECKING:  #222 (line in Coconut source)
                        assert tycon is _Callable  #222 (line in Coconut source)
                    return "FUN"  #222 (line in Coconut source)

        if not _coconut_match_check_4:  #223 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], TypeRep)):  #223 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
                if TYPE_CHECKING:  #223 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                    _coconut_match_temp_150 = _coconut_sentinel  #223 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_sentinel  #223 (line in Coconut source)
                    tycon = _coconut_sentinel  #223 (line in Coconut source)
                if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                    _coconut_match_temp_150 = _coconut_match_args[0]  #223 (line in Coconut source)
                    _coconut_match_temp_152 = TypeRep  #223 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_150, _coconut_match_temp_152)):  #223 (line in Coconut source)
                        _coconut_match_temp_151 = _coconut.getattr(_coconut_match_temp_152, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_152)  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_4 = True  #223 (line in Coconut source)
                if _coconut_match_check_4:  #223 (line in Coconut source)
                    _coconut_match_check_4 = False  #223 (line in Coconut source)
                    if not _coconut_match_check_4:  #223 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_sentinel  #223 (line in Coconut source)
                        if _coconut_match_temp_151:  #223 (line in Coconut source)
                            if TYPE_CHECKING:  #223 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_150, TypeRep)  #223 (line in Coconut source)
                                _coconut_match_temp_153 = _coconut_match_temp_150  #223 (line in Coconut source)
                            else:  #223 (line in Coconut source)
                                _coconut_match_temp_153 = _coconut_tuple_getitem(_coconut_match_temp_150, _coconut_all_fields)  #223 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_153) >= 2:  #223 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_match_temp_153[0]  #223 (line in Coconut source)
                                _coconut_match_temp_154 = (_coconut.len(_coconut_match_temp_153) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_150, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_153) <= _coconut.len(_coconut.getattr(_coconut_match_temp_150, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_150, "_coconut_data_defaults", {}) and _coconut_match_temp_153[i] == _coconut.getattr(_coconut_match_temp_150, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_150, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_150, "__match_args__") else _coconut.len(_coconut_match_temp_153) == 2  #223 (line in Coconut source)
                                if _coconut_match_temp_154:  #223 (line in Coconut source)
                                    _coconut_match_check_4 = True  #223 (line in Coconut source)
                        if _coconut_match_check_4:  #223 (line in Coconut source)
                            if _coconut_match_set_name_tycon is not _coconut_sentinel:  #223 (line in Coconut source)
                                tycon = _coconut_match_set_name_tycon  #223 (line in Coconut source)

                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #223 (line in Coconut source)
                        if not _coconut_match_temp_151:  #223 (line in Coconut source)
                            _coconut_match_temp_155 = _coconut_self_match(TypeRep, _coconut_match_temp_150)  #223 (line in Coconut source)
                            _coconut_match_check_4 = True  #223 (line in Coconut source)
                        if _coconut_match_check_4:  #223 (line in Coconut source)
                            _coconut_match_check_4 = False  #223 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #223 (line in Coconut source)
                                if _coconut_match_temp_155:  #223 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports 1)")  #223 (line in Coconut source)
                                    _coconut_match_check_4 = True  #223 (line in Coconut source)

                            if not _coconut_match_check_4:  #223 (line in Coconut source)
                                _coconut_match_set_name_tycon = _coconut_sentinel  #223 (line in Coconut source)
                                if not _coconut_match_temp_155:  #223 (line in Coconut source)
                                    _coconut_match_temp_156 = _coconut.getattr(TypeRep, '__match_args__', ())  # type: _coconut.typing.Any  #223 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_156) is not _coconut.tuple:  #223 (line in Coconut source)
                                        raise _coconut.TypeError("TypeRep.__match_args__ must be a tuple")  #223 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_156) < 2:  #223 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'TypeRep' only supports %s)" % (_coconut.len(_coconut_match_temp_156),))  #223 (line in Coconut source)
                                    _coconut_match_temp_157 = _coconut.getattr(_coconut_match_temp_150, _coconut_match_temp_156[0], _coconut_sentinel)  #223 (line in Coconut source)
                                    _coconut_match_temp_158 = _coconut.getattr(_coconut_match_temp_150, _coconut_match_temp_156[1], _coconut_sentinel)  #223 (line in Coconut source)
                                    if (_coconut_match_temp_157 is not _coconut_sentinel) and (_coconut_match_temp_158 is not _coconut_sentinel):  #223 (line in Coconut source)
                                        _coconut_match_set_name_tycon = _coconut_match_temp_157  #223 (line in Coconut source)
                                        _coconut_match_check_4 = True  #223 (line in Coconut source)
                                if _coconut_match_check_4:  #223 (line in Coconut source)
                                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #223 (line in Coconut source)
                                        tycon = _coconut_match_set_name_tycon  #223 (line in Coconut source)





            if _coconut_match_check_4:  #223 (line in Coconut source)

                    return _coconut_tail_call_of(_con_name)(tycon)  #223 (line in Coconut source)



        if _coconut_match_check_4 is False:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tycon_name:', _coconut_match_args)  #218 (line in Coconut source)




@_coconut_tco  #226 (line in Coconut source)
def typeRepTyCon(rep: TypeRep) -> TyCon:  #226 (line in Coconut source)
    """
    typeRepTyCon :: TypeRep -> TyCon
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(TyCon)(_tycon_name(rep), getattr(rep.tycon, "__module__", "builtins"))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepTyCon)  #226 (line in Coconut source)


def typeRepArgs(rep: TypeRep) -> T.List[TypeRep]:  #233 (line in Coconut source)
    """
    typeRepArgs :: TypeRep -> [TypeRep]
    """  #236 (line in Coconut source)
    return list(rep.args)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepArgs)  #233 (line in Coconut source)


def splitTyConApp(rep: TypeRep) -> (_coconut.typing.Tuple[TyCon, T.List[TypeRep]]):  #240 (line in Coconut source)
    """
    splitTyConApp :: TypeRep -> (TyCon, [TypeRep])
    """  #243 (line in Coconut source)
    return (typeRepTyCon(rep), typeRepArgs(rep))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitTyConApp)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def funResultTy(fun: TypeRep, arg: TypeRep) -> Maybe:  #247 (line in Coconut source)
    """
    funResultTy :: TypeRep -> TypeRep -> Maybe TypeRep
    -- the result type of applying a function of type fun to an arg
    """  #251 (line in Coconut source)
    if fun.tycon is _Callable and _matches(arg, fun.args[0]):  #252 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fun.args[1])  #252 (line in Coconut source)
    return nothing  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funResultTy)  #247 (line in Coconut source)


def showsTypeRep(rep: TypeRep) -> T.Any:  #255 (line in Coconut source)
    """
    showsTypeRep :: TypeRep -> ShowS
    """  #258 (line in Coconut source)
    return lambda s: _show_rep(0, rep) + s  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsTypeRep)  #255 (line in Coconut source)


def tyConName(tycon: TyCon) -> str:  #262 (line in Coconut source)
    return tycon.tyConName  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConName)  #262 (line in Coconut source)


def tyConModule(tycon: TyCon) -> str:  #265 (line in Coconut source)
    return tycon.tyConModule  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConModule)  #265 (line in Coconut source)


__all__ = ["TypeRep", "TyCon", "typeOf", "typeRep", "cast", "eqT", "Refl", "typeRepTyCon", "typeRepArgs", "splitTyConApp", "funResultTy", "showsTypeRep", "tyConName", "tyConModule"]  #268 (line in Coconut source)
