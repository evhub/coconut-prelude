#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14049a90

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Typeable/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.typevars import TypeForm  #25 (line in Coconut source)
from prelude.util import _union_of  #26 (line in Coconut source)
from prelude.util import same_type  #26 (line in Coconut source)
from prelude.util import unalias  #26 (line in Coconut source)


class TyCon(_coconut.typing.NamedTuple("TyCon", [("tyConName", 'str'), ("tyConModule", 'str')])):  #29 (line in Coconut source)
    """
    data TyCon
    -- a type constructor's name and module (Maybe from prelude.base.types)
    """  #33 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('tyConName', 'tyConModule')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        tyConName: str  #29 (line in Coconut source)
        tyConModule: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tyConName, tyConModule,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    def __show__(self) -> str:  #35 (line in Coconut source)
        return self.tyConName  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tyConName', 'tyConModule'))  #35 (line in Coconut source)

class TypeRep(_coconut.typing.NamedTuple("TypeRep", [("tycon", 'T.Any'), ("args", 'T.Tuple[TypeRep, ...]')])):  #38 (line in Coconut source)
    """
    data TypeRep
    -- a type: a type constructor (a Python class, T.Any, or a TypeVar)
    --  applied to type arguments
    """  #43 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('tycon', 'args')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        tycon: T.Any  #38 (line in Coconut source)
        args: T.Tuple[TypeRep, ...]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tycon, args,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    def __new__(cls, tycon: T.Any, args: T.Tuple[TypeRep, ...]=()):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tycon, args))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #38 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0]}  #38 (line in Coconut source)

    @_coconut_tco  #45 (line in Coconut source)
    def __show__(self) -> str:  #45 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __str__(self) -> str:  #47 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #47 (line in Coconut source)


#: the Haskell names of Python's built-in types

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tycon', 'args'))  #47 (line in Coconut source)

_names: T.Dict[T.Any, str] = {  #51 (line in Coconut source)
    bool: "Bool",  #52 (line in Coconut source)
    int: "Integer",  #53 (line in Coconut source)
    float: "Double",  #54 (line in Coconut source)
    complex: "Complex Double",  #55 (line in Coconut source)
    str: "[Char]",  #56 (line in Coconut source)
    bytes: "ByteString",  #57 (line in Coconut source)
    type(None): "()",  #58 (line in Coconut source)
    _Fraction: "Rational",  #59 (line in Coconut source)
    T.Any: "Any"}  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _con_name(tycon: T.Any) -> str:  #64 (line in Coconut source)
    if tycon in _names:  #66 (line in Coconut source)
        return _names[tycon]  #66 (line in Coconut source)
    if (isinstance)(tycon, T.TypeVar):  #69 (line in Coconut source)
        return _coconut_tail_call_of(tycon.__name__.removeprefix("_coconut_typevar_").rstrip(  #67 (line in Coconut source)
                "_0123456789"  #68 (line in Coconut source)
            ).lower)()  #69 (line in Coconut source)
    if (isinstance)(tycon, type) and (issubclass)(tycon, _Mapping):  #70 (line in Coconut source)
        return "Map"  #70 (line in Coconut source)
    if (isinstance)(tycon, type) and (issubclass)(tycon, _Set):  #71 (line in Coconut source)
        return "Set"  #71 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(tycon, "__name__", repr(tycon))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_con_name)  #64 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def _show_rep(d: int, rep: TypeRep) -> str:  #76 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(rep, TypeRep):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(rep)  #76 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #79 (line in Coconut source)
            _coconut_case_tycon_0 = rep.tycon  #79 (line in Coconut source)
            _coconut_case_args_0 = rep.args  #79 (line in Coconut source)
            if _coconut_case_tycon_0 is tuple:  #79 (line in Coconut source)
                return "(" + ",".join((_show_rep(0, a) for a in _coconut_case_args_0)) + ")"  #79 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 1 and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_tycon_1 = _coconut_sentinel  #80 (line in Coconut source)
            elem = rep.args[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            if _coconut_case_tycon_1 is list:  #80 (line in Coconut source)
                return "[" + _show_rep(0, elem) + "]"  #80 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 2 and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_tycon_2 = _coconut_sentinel  #81 (line in Coconut source)
            arg = rep.args[0]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            res = rep.args[1]  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
            if _coconut_case_tycon_2 is _Callable:  #81 (line in Coconut source)
                return _paren(  #81 (line in Coconut source)
                    d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #82 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 0 and _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_tycon_3 = _coconut_sentinel  #84 (line in Coconut source)
            return _con_name(_coconut_case_tycon_3)  #84 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #85 (line in Coconut source)
            _coconut_case_tycon_4 = _coconut_sentinel  #85 (line in Coconut source)
            _coconut_case_args_1 = rep.args  #85 (line in Coconut source)
            return _paren(d > 10, " ".join([_con_name(_coconut_case_tycon_4),] + [_show_rep(11, a) for a in _coconut_case_args_1]))  #85 (line in Coconut source)


        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('2 d, rep', {"d": 'int', "rep": 'TypeRep', "return": 'str'})  #77 (line in Coconut source)
    def _show_rep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TypeRep):  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TypeRep and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, TypeRep, 'TypeRep', 2)  #79 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_1[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_1[1]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #79 (line in Coconut source)
                args = _coconut_match_set_name_args  #79 (line in Coconut source)
                if tycon is tuple:  #79 (line in Coconut source)

                    return "(" + ",".join((_show_rep(0, a) for a in args)) + ")"  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TypeRep):  #80 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TypeRep and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, TypeRep, 'TypeRep', 2)  #80 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_3[0]  #80 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[1]  #80 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #80 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_4[0]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #80 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #80 (line in Coconut source)
                if tycon is list:  #80 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #80 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                    return "[" + _show_rep(0, elem) + "]"  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, TypeRep):  #81 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is TypeRep and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, TypeRep, 'TypeRep', 2)  #81 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_6[0]  #81 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[1]  #81 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #81 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_7[0]  #81 (line in Coconut source)
                            _coconut_match_set_name_res = _coconut_match_temp_7[1]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                d = _coconut_match_set_name_d  #81 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #81 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #81 (line in Coconut source)
                res = _coconut_match_set_name_res  #81 (line in Coconut source)
                if tycon is _Callable:  #81 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #81 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(  #81 (line in Coconut source)
                        d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #82 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_match_check_0 = False  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TypeRep):  #84 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TypeRep and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, TypeRep, 'TypeRep', 2)  #84 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_9[0]  #84 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[1]  #84 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 0):  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #84 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #84 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                return _coconut_tail_call_of(_con_name)(tycon)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TypeRep):  #85 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is TypeRep and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, TypeRep, 'TypeRep', 2)  #85 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_12[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_12[1]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                d = _coconut_match_set_name_d  #85 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #85 (line in Coconut source)
                args = _coconut_match_set_name_args  #85 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(d > 10, " ".join([_con_name(tycon),] + [_show_rep(11, a) for a in args]))  #85 (line in Coconut source)



        if _coconut_match_check_0 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_rep:', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




def _paren(cond: bool, s: str) -> str:  #88 (line in Coconut source)
    return "(" + s + ")" if cond else s  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #88 (line in Coconut source)


class _Callable():  #91 (line in Coconut source)
    """The type constructor of function types (shown as ->)."""  #92 (line in Coconut source)


_any: TypeRep = TypeRep(T.Any)  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


def _fun_rep(params: T.List[TypeRep], result: TypeRep) -> TypeRep:  #98 (line in Coconut source)
    """The curried function type params[0] -> params[1] -> ... -> result."""  #99 (line in Coconut source)
    return reduce(lambda acc, p: TypeRep(_Callable, (p, acc)), reversed(params), result)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fun_rep)  #98 (line in Coconut source)


def typeRep(tp: T.Any) -> TypeRep:  #103 (line in Coconut source)
    """
    typeRep :: forall a. Typeable a => TypeRep a
    -- the TypeRep of a type, given as a class or a typing annotation:
    --  typeRep(T.List[int]) is [Integer], and typeRep(Just) is Maybe
    """  #108 (line in Coconut source)
    return (lambda u: _type_rep(T.get_origin(u), T.get_args(u), u))(unalias(tp))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRep)  #103 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _type_rep(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> TypeRep:  #112 (line in Coconut source)

        _coconut_case_item_0 = args  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #114 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #114 (line in Coconut source)
            _coconut_case_origin_0 = origin  #114 (line in Coconut source)
            params = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
            result = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
            if _coconut_case_origin_0 is _abc_Callable and (isinstance)(params, list):  #114 (line in Coconut source)
                return _fun_rep([typeRep(p) for p in params], typeRep(result))  #115 (line in Coconut source)
        _coconut_case_item_1 = args  #116 (line in Coconut source)
        if _coconut.bool():  #116 (line in Coconut source)
            elem = _coconut_sentinel  #116 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #116 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #116 (line in Coconut source)
            _coconut_case_origin_1 = origin  #116 (line in Coconut source)
            rest = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            if _coconut_case_origin_1 is tuple and rest is Ellipsis:  #116 (line in Coconut source)
                return TypeRep(list, (typeRep(elem),))  #116 (line in Coconut source)
        _coconut_case_args_2 = _coconut_sentinel  #117 (line in Coconut source)
        _coconut_case_origin_2 = origin  #117 (line in Coconut source)
        if _coconut_case_origin_2 is not None:  #117 (line in Coconut source)
            return TypeRep(_canonical(_coconut_case_origin_2), tuple(map(typeRep, _coconut_case_args_2)))  #117 (line in Coconut source)
        _coconut_case_item_2 = origin  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            assert _coconut_case_item_2 is None  #118 (line in Coconut source)
            _coconut_case_tp_0 = tp  #118 (line in Coconut source)
            if _coconut_case_tp_0 is None:  #118 (line in Coconut source)
                return TypeRep(type(None))  #118 (line in Coconut source)
        _coconut_case_item_3 = origin  #119 (line in Coconut source)
        _coconut_case_item_4 = tp  #119 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #119 (line in Coconut source)
            assert _coconut_case_item_3 is None  #119 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_0)  #119 (line in Coconut source)
            return TypeRep(_canonical(_coconut_case_tp_1))  #119 (line in Coconut source)
        if origin is None:  #120 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #120 (line in Coconut source)
            return TypeRep(_coconut_case_tp_2)  #120 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'TypeRep'})  #113 (line in Coconut source)
    def _type_rep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_1:  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #114 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #114 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_13[0]  #114 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_13[1]  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #114 (line in Coconut source)
                params = _coconut_match_set_name_params  #114 (line in Coconut source)
                result = _coconut_match_set_name_result  #114 (line in Coconut source)
                if origin is _abc_Callable and (isinstance)(params, list):  #114 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #114 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _type_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                    return _coconut_tail_call_of(_fun_rep)([typeRep(p) for p in params], typeRep(result))  #115 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_1 = False  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #116 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #116 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_14[0]  #116 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #116 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #116 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #116 (line in Coconut source)
                if origin is tuple and rest is Ellipsis:  #116 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _type_rep:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    return TypeRep(list, (typeRep(elem),))  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_1 = False  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #117 (line in Coconut source)
                args = _coconut_match_set_name_args  #117 (line in Coconut source)
                if origin is not None:  #117 (line in Coconut source)

                    return TypeRep(_canonical(origin), tuple(map(typeRep, args)))  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_1 = False  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                if _coconut_match_args[0] is None:  #118 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #118 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_15  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #118 (line in Coconut source)
                if tp is None:  #118 (line in Coconut source)

                    return TypeRep(type(None))  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_1 = False  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                if _coconut_match_args[0] is None:  #119 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #119 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, type):  #119 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_16  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #119 (line in Coconut source)

                return TypeRep(_canonical(tp))  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                if _coconut_match_args[0] is None:  #120 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #120 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_17  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #120 (line in Coconut source)

                return TypeRep(tp)  #120 (line in Coconut source)



        if _coconut_match_check_1 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_rep:', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




def _canonical(cls: type) -> T.Any:  #123 (line in Coconut source)
    """The type constructor for cls: a union variant's union, or a container type's Haskell type."""  #124 (line in Coconut source)
    return (  #125 (line in Coconut source)
        union if (union := _union_of(cls)) is not None  #126 (line in Coconut source)
        else list if (issubclass)(cls, _Sequence) and not (issubclass)(cls, (str, bytes, tuple))  #128 (line in Coconut source)
        else dict if (issubclass)(cls, _Mapping)  #129 (line in Coconut source)
        else frozenset if (issubclass)(cls, _Set)  #130 (line in Coconut source)
        else cls)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #123 (line in Coconut source)


def _arg_from_fields(x: T.Any, param: T.TypeVar) -> TypeRep:  #135 (line in Coconut source)
    """The type argument for param in x: the type of x's first field whose annotation is param."""  #136 (line in Coconut source)
    try:  #137 (line in Coconut source)
        hints = T.get_type_hints(type(x))  #138 (line in Coconut source)
    except Exception:  #139 (line in Coconut source)
        return _any  #140 (line in Coconut source)
    return next(  #141 (line in Coconut source)
        (typeOf(getattr(x, name)) for name in getattr(x, "_fields", ()) if same_type(hints.get(name), param)), _any)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg_from_fields)  #135 (line in Coconut source)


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

        if _coconut.isinstance(x, bool):  #154 (line in Coconut source)
            _coconut_case_x_0 = x  #154 (line in Coconut source)
            return TypeRep(bool)  #154 (line in Coconut source)
        _coconut_case_item_5 = x  #155 (line in Coconut source)
        if _coconut.bool():  #155 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #155 (line in Coconut source)
            return TypeRep(tuple, tuple(map(typeOf, _coconut_case_x_1)))  #155 (line in Coconut source)
        _coconut_case_item_6 = x  #156 (line in Coconut source)
        if _coconut.bool():  #156 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #156 (line in Coconut source)
            return TypeRep(type(_coconut_case_x_2))  #156 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #157 (line in Coconut source)
        if hasattr(_coconut_case_x_3, "_fields") and getattr(type(_coconut_case_x_3), "__parameters__", ()):  #157 (line in Coconut source)
            tycon = _canonical(type(_coconut_case_x_3))  #158 (line in Coconut source)
            return TypeRep(tycon, tuple((_arg_from_fields(_coconut_case_x_3, p) for p in tycon.__parameters__)))  #159 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #160 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #160 (line in Coconut source)
            k, v = next(iter(_coconut_case_x_4.items())) if _coconut_case_x_4 else (None, None)  #161 (line in Coconut source)
            return TypeRep(dict, (typeOf(k), typeOf(v)) if _coconut_case_x_4 else (_any, _any))  #162 (line in Coconut source)
        _coconut_case_item_7 = x  #163 (line in Coconut source)
        if _coconut.bool():  #163 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #163 (line in Coconut source)
            return TypeRep(_canonical(type(_coconut_case_x_5)), (_first_rep(_coconut_case_x_5),))  #163 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #164 (line in Coconut source)
        if callable(_coconut_case_x_6) and not isinstance(_coconut_case_x_6, type):  #164 (line in Coconut source)
            return _function_rep(_coconut_case_x_6)  #164 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #165 (line in Coconut source)
        return TypeRep(_canonical(type(_coconut_case_x_7)))  #165 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'TypeRep'})  #152 (line in Coconut source)
    def typeOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #149 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, bool):  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return TypeRep(bool)  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_19):  #155 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)

                return TypeRep(tuple, tuple(map(typeOf, x)))  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, (str, bytes)):  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)

                return TypeRep(type(x))  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  #157 (line in Coconut source)
                if hasattr(x, "_fields") and getattr(type(x), "__parameters__", ()):  #157 (line in Coconut source)

                    tycon = _canonical(type(x))  #158 (line in Coconut source)
                    return TypeRep(tycon, tuple((_arg_from_fields(x, p) for p in tycon.__parameters__)))  #159 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    _coconut_match_check_2 = False  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _Mapping):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                k, v = next(iter(x.items())) if x else (None, None)  #161 (line in Coconut source)
                return TypeRep(dict, (typeOf(k), typeOf(v)) if x else (_any, _any))  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, (list, _Set)):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)

                return TypeRep(_canonical(type(x)), (_first_rep(x),))  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)
                if callable(x) and not isinstance(x, type):  #164 (line in Coconut source)

                    return _coconut_tail_call_of(_function_rep)(x)  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut_match_check_2 = False  #164 (line in Coconut source)

        if not _coconut_match_check_2:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_2 = True  #165 (line in Coconut source)
            if _coconut_match_check_2:  #165 (line in Coconut source)
                x = _coconut_match_set_name_x  #165 (line in Coconut source)

                return TypeRep(_canonical(type(x)))  #165 (line in Coconut source)



        if _coconut_match_check_2 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOf:', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




@_coconut_tco  #168 (line in Coconut source)
def _function_rep(func: T.Any) -> TypeRep:  #168 (line in Coconut source)
    """A function's type, from its annotations (Any where it has none)."""  #169 (line in Coconut source)
    import inspect as _inspect  #170 (line in Coconut source)
    try:  #171 (line in Coconut source)
        hints = T.get_type_hints(func)  #172 (line in Coconut source)
        params = _inspect.signature(func).parameters  #173 (line in Coconut source)
    except Exception:  #174 (line in Coconut source)
        return TypeRep(_Callable, (_any, _any))  #175 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)(  #176 (line in Coconut source)
        [typeRep(hints[p]) if p in hints else _any for p in params] or [TypeRep(type(None)),],  #177 (line in Coconut source)
        typeRep(hints["return"]) if "return" in hints else _any)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_rep)  #168 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    def _matches(have: TypeRep, want: TypeRep) -> bool:  #182 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #182 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #182 (line in Coconut source)
            if _coconut.isinstance(have, TypeRep):  #182 (line in Coconut source)
                if _coconut.isinstance(want, TypeRep):  #182 (line in Coconut source)
                    pass  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut.match_must_be_total(want)  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(have)  #182 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep):  #185 (line in Coconut source)
            _coconut_case_have_con_0 = have.tycon  #185 (line in Coconut source)
            if _coconut_case_have_con_0 is T.Any:  #185 (line in Coconut source)
                return True  #185 (line in Coconut source)
        if _coconut.isinstance(want, TypeRep):  #186 (line in Coconut source)
            _coconut_case_want_con_0 = want.tycon  #186 (line in Coconut source)
            if _coconut_case_want_con_0 is T.Any or (isinstance)(_coconut_case_want_con_0, T.TypeVar):  #186 (line in Coconut source)
                return True  #186 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep) and _coconut.isinstance(want, TypeRep):  #187 (line in Coconut source)
            _coconut_case_have_con_1 = _coconut_case_want_con_1 = _coconut_sentinel  #187 (line in Coconut source)
            have_args = have.args  #187 (line in Coconut source)
            want_args = want.args  #187 (line in Coconut source)
            return _coconut_case_have_con_1 == _coconut_case_want_con_1 and (  #188 (line in Coconut source)
                not want_args  #189 (line in Coconut source)
                or len(have_args) == len(want_args) and all((_matches(h, w) for h, w in zip(have_args, want_args))))  #190 (line in Coconut source)


        raise _coconut.NotImplementedError  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    @_coconut_match_params('2 have, want', {"have": 'TypeRep', "want": 'TypeRep', "return": 'bool'})  #182 (line in Coconut source)
    def _matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #182 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        if not _coconut_match_check_3:  #185 (line in Coconut source)
            if _coconut_match_args_len == 2:  #185 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, TypeRep):  #185 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is TypeRep and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, TypeRep, 'TypeRep', 2)  #185 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_have_con = _coconut_match_temp_27[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                have_con = _coconut_match_set_name_have_con  #185 (line in Coconut source)
                if have_con is T.Any:  #185 (line in Coconut source)

                    return True  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_3 = False  #185 (line in Coconut source)

        if not _coconut_match_check_3:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2:  #186 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, TypeRep):  #186 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is TypeRep and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, TypeRep, 'TypeRep', 2)  #186 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_match_temp_29[0]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_3 = True  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                want_con = _coconut_match_set_name_want_con  #186 (line in Coconut source)
                if want_con is T.Any or (isinstance)(want_con, T.TypeVar):  #186 (line in Coconut source)

                    return True  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_3 = False  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2:  #187 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #187 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_30, TypeRep)) and (_coconut.isinstance(_coconut_match_temp_31, TypeRep)):  #187 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is TypeRep and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, TypeRep, 'TypeRep', 2)  #187 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is TypeRep and _coconut.len(_coconut_match_temp_31) == 2 else _coconut_match_data_fields(_coconut_match_temp_31, TypeRep, 'TypeRep', 2)  #187 (line in Coconut source)
                    if (_coconut_match_temp_32 is not None) and (_coconut_match_temp_33 is not None):  #187 (line in Coconut source)
                        _coconut_match_set_name_have_con = _coconut_match_temp_32[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_have_args = _coconut_match_temp_32[1]  #187 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_match_temp_33[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_want_args = _coconut_match_temp_33[1]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                have_con = _coconut_match_set_name_have_con  #187 (line in Coconut source)
                have_args = _coconut_match_set_name_have_args  #187 (line in Coconut source)
                want_con = _coconut_match_set_name_want_con  #187 (line in Coconut source)
                want_args = _coconut_match_set_name_want_args  #187 (line in Coconut source)

                return have_con == want_con and (  #188 (line in Coconut source)
                    not want_args  #189 (line in Coconut source)
                    or len(have_args) == len(want_args) and all((_matches(h, w) for h, w in zip(have_args, want_args))))  #190 (line in Coconut source)



        if _coconut_match_check_3 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matches:', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def cast(tp: TypeForm[_coconut_typevar_A_0], x: T.Any) -> Maybe[_coconut_typevar_A_0]:  #194 (line in Coconut source)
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


#: data (a :: k1) :~~: (b :: k2) where HRefl :: a :~~: a
#: -- Python's types don't have kinds, so it's the same as Refl
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ()  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)

HRefl = Refl  #212 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def eqTypeRep(a: TypeRep, b: TypeRep) -> Maybe[Refl]:  #215 (line in Coconut source)
    """
    eqTypeRep :: TypeRep a -> TypeRep b -> Maybe (a :~~: b)
    """  #218 (line in Coconut source)
    if a == b:  #219 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #219 (line in Coconut source)
    return nothing  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqTypeRep)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def eqT(a: T.Any, b: T.Any) -> Maybe:  #222 (line in Coconut source)
    """
    eqT :: forall a b. (Typeable a, Typeable b) => Maybe (a :~: b)
    -- Just(Refl()) if a and b are the same type
    """  #226 (line in Coconut source)
    if typeRep(a) == typeRep(b):  #227 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #227 (line in Coconut source)
    return nothing  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqT)  #222 (line in Coconut source)


if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def _tycon_name(rep: TypeRep) -> str:  #230 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #230 (line in Coconut source)
            if _coconut.isinstance(rep, TypeRep):  #230 (line in Coconut source)
                pass  #230 (line in Coconut source)
            else:  #230 (line in Coconut source)
                _coconut.match_must_be_total(rep)  #230 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #232 (line in Coconut source)
            _coconut_case_tycon_5 = rep.tycon  #232 (line in Coconut source)
            if _coconut_case_tycon_5 is list:  #232 (line in Coconut source)
                return "[]"  #232 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #233 (line in Coconut source)
            _coconut_case_tycon_6 = _coconut_sentinel  #233 (line in Coconut source)
            args = rep.args  #233 (line in Coconut source)
            if _coconut_case_tycon_6 is tuple:  #233 (line in Coconut source)
                return "(" + "," * max(len(args) - 1, 0) + ")"  #233 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #234 (line in Coconut source)
            _coconut_case_tycon_7 = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut_case_tycon_7 is _Callable:  #234 (line in Coconut source)
                return "FUN"  #234 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #235 (line in Coconut source)
            _coconut_case_tycon_8 = _coconut_sentinel  #235 (line in Coconut source)
            return _con_name(_coconut_case_tycon_8)  #235 (line in Coconut source)


        raise _coconut.NotImplementedError  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('1 rep', {"rep": 'TypeRep', "return": 'str'})  #231 (line in Coconut source)
    def _tycon_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if not _coconut_match_check_4:  #232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, TypeRep):  #232 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is TypeRep and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, TypeRep, 'TypeRep', 2)  #232 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_35[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_4 = True  #232 (line in Coconut source)
            if _coconut_match_check_4:  #232 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #232 (line in Coconut source)
                if tycon is list:  #232 (line in Coconut source)

                    return "[]"  #232 (line in Coconut source)
                else:  #232 (line in Coconut source)
                    _coconut_match_check_4 = False  #232 (line in Coconut source)

        if not _coconut_match_check_4:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, TypeRep):  #233 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is TypeRep and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, TypeRep, 'TypeRep', 2)  #233 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_37[0]  #233 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_37[1]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_4 = True  #233 (line in Coconut source)
            if _coconut_match_check_4:  #233 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #233 (line in Coconut source)
                args = _coconut_match_set_name_args  #233 (line in Coconut source)
                if tycon is tuple:  #233 (line in Coconut source)

                    return "(" + "," * max(len(args) - 1, 0) + ")"  #233 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut_match_check_4 = False  #233 (line in Coconut source)

        if not _coconut_match_check_4:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, TypeRep):  #234 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is TypeRep and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, TypeRep, 'TypeRep', 2)  #234 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_39[0]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_4 = True  #234 (line in Coconut source)
            if _coconut_match_check_4:  #234 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #234 (line in Coconut source)
                if tycon is _Callable:  #234 (line in Coconut source)

                    return "FUN"  #234 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_4 = False  #234 (line in Coconut source)

        if not _coconut_match_check_4:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, TypeRep):  #235 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is TypeRep and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, TypeRep, 'TypeRep', 2)  #235 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_41[0]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_4 = True  #235 (line in Coconut source)
            if _coconut_match_check_4:  #235 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #235 (line in Coconut source)

                return _coconut_tail_call_of(_con_name)(tycon)  #235 (line in Coconut source)



        if _coconut_match_check_4 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tycon_name:', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)




def typeRepTyCon(rep: TypeRep) -> TyCon:  #238 (line in Coconut source)
    """
    typeRepTyCon :: TypeRep -> TyCon
    """  #241 (line in Coconut source)
    return TyCon(_tycon_name(rep), getattr(rep.tycon, "__module__", "builtins"))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepTyCon)  #238 (line in Coconut source)


def typeRepArgs(rep: TypeRep) -> T.List[TypeRep]:  #245 (line in Coconut source)
    """
    typeRepArgs :: TypeRep -> [TypeRep]
    """  #248 (line in Coconut source)
    return list(rep.args)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepArgs)  #245 (line in Coconut source)


def splitTyConApp(rep: TypeRep) -> (_coconut.typing.Tuple[TyCon, T.List[TypeRep]]):  #252 (line in Coconut source)
    """
    splitTyConApp :: TypeRep -> (TyCon, [TypeRep])
    """  #255 (line in Coconut source)
    return (typeRepTyCon(rep), typeRepArgs(rep))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitTyConApp)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def funResultTy(fun: TypeRep, arg: TypeRep) -> Maybe:  #259 (line in Coconut source)
    """
    funResultTy :: TypeRep -> TypeRep -> Maybe TypeRep
    -- the result type of applying a function of type fun to an arg
    """  #263 (line in Coconut source)
    if fun.tycon is _Callable and _matches(arg, fun.args[0]):  #264 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fun.args[1])  #264 (line in Coconut source)
    return nothing  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funResultTy)  #259 (line in Coconut source)


def showsTypeRep(rep: TypeRep) -> T.Any:  #267 (line in Coconut source)
    """
    showsTypeRep :: TypeRep -> ShowS
    """  #270 (line in Coconut source)
    return lambda s: _show_rep(0, rep) + s  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsTypeRep)  #267 (line in Coconut source)


def tyConName(tycon: TyCon) -> str:  #274 (line in Coconut source)
    return tycon.tyConName  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConName)  #274 (line in Coconut source)


def tyConModule(tycon: TyCon) -> str:  #277 (line in Coconut source)
    return tycon.tyConModule  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConModule)  #277 (line in Coconut source)


heqT = eqT  #280 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def gcast(from_: T.Any, to: T.Any, x: T.Any) -> Maybe:  #283 (line in Coconut source)
    """
    gcast :: forall a b t. (Typeable a, Typeable b) => t a -> Maybe (t b)
    -- Just(x) if from_ and to are the same type (a value of type t(a), such
    --  as a function, often can't say what a is, so this takes both types)
    """  #288 (line in Coconut source)
    if typeRep(from_) == typeRep(to):  #289 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #289 (line in Coconut source)
    return nothing  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcast)  #283 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def mkFunTy(arg: TypeRep, res: TypeRep) -> TypeRep:  #292 (line in Coconut source)
    """
    mkFunTy :: TypeRep -> TypeRep -> TypeRep
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)([arg,], res)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFunTy)  #292 (line in Coconut source)


def tyConPackage(tycon: TyCon) -> str:  #299 (line in Coconut source)
    """
    tyConPackage :: TyCon -> String
    -- the top-level package of the type's module
    """  #303 (line in Coconut source)
    return tycon.tyConModule.partition(".")[0]  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConPackage)  #299 (line in Coconut source)


def rnfTypeRep(rep: TypeRep) -> (_coconut.typing.Tuple[()]):  #307 (line in Coconut source)
    """
    rnfTypeRep :: TypeRep -> ()
    -- (Python has already evaluated rep)
    """  #311 (line in Coconut source)
    return ()  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnfTypeRep)  #307 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "TypeRep",  #316 (line in Coconut source)
    "TyCon",  #317 (line in Coconut source)
    "typeOf",  #318 (line in Coconut source)
    "typeRep",  #319 (line in Coconut source)
    "cast",  #320 (line in Coconut source)
    "eqT",  #321 (line in Coconut source)
    "Refl",  #322 (line in Coconut source)
    "typeRepTyCon",  #323 (line in Coconut source)
    "typeRepArgs",  #324 (line in Coconut source)
    "splitTyConApp",  #325 (line in Coconut source)
    "funResultTy",  #326 (line in Coconut source)
    "showsTypeRep",  #327 (line in Coconut source)
    "tyConName",  #328 (line in Coconut source)
    "tyConModule",  #329 (line in Coconut source)
    "HRefl",  #330 (line in Coconut source)
    "eqTypeRep",  #331 (line in Coconut source)
    "heqT",  #332 (line in Coconut source)
    "gcast",  #333 (line in Coconut source)
    "mkFunTy",  #334 (line in Coconut source)
    "tyConPackage",  #335 (line in Coconut source)
    "rnfTypeRep"]  #336 (line in Coconut source)
