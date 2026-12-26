#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd92515bb

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #20 (line in Coconut source)
from collections.abc import Set as _Set  #20 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #20 (line in Coconut source)
from collections.abc import Callable as _abc_Callable  #20 (line in Coconut source)
from fractions import Fraction as _Fraction  #26 (line in Coconut source)

from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #29 (line in Coconut source)
from prelude.typevars import TypeForm  #30 (line in Coconut source)
from prelude.util import _union_of  #31 (line in Coconut source)
from prelude.util import same_type  #31 (line in Coconut source)
from prelude.util import unalias  #31 (line in Coconut source)


class TyCon(_coconut.NamedTuple("TyCon", [("tyConName", 'str'), ("tyConModule", 'str')])):  #34 (line in Coconut source)
    """
    data TyCon
    -- a type constructor's name and module (Maybe from prelude.base.types)
    """  #38 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('tyConName', 'tyConModule')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        tyConName: str  #34 (line in Coconut source)
        tyConModule: str  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tyConName, tyConModule,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __show__(self) -> str:  #40 (line in Coconut source)
        return self.tyConName  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tyConName', 'tyConModule'))  #40 (line in Coconut source)

class TypeRep(_coconut.NamedTuple("TypeRep", [("tycon", 'T.Any'), ("args", 'T.Tuple[TypeRep, ...]')])):  #43 (line in Coconut source)
    """
    data TypeRep
    -- a type: a type constructor (a Python class, T.Any, or a TypeVar)
    --  applied to type arguments
    """  #48 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('tycon', 'args')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        tycon: T.Any  #43 (line in Coconut source)
        args: T.Tuple[TypeRep, ...]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tycon, args,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls, tycon: T.Any, args: T.Tuple[TypeRep, ...]=()):  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tycon, args))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #43 (line in Coconut source)
        _field_defaults = {"args": __new__.__defaults__[0]}  #43 (line in Coconut source)

    @_coconut_tco  #50 (line in Coconut source)
    def __show__(self) -> str:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __str__(self) -> str:  #52 (line in Coconut source)
        return _coconut_tail_call_of(_show_rep)(0, self)  #52 (line in Coconut source)


    #: the Haskell names of Python's built-in types

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tycon', 'args'))  #52 (line in Coconut source)

_names: T.Dict[T.Any, str] = {  #56 (line in Coconut source)
    bool: "Bool",  #57 (line in Coconut source)
    int: "Integer",  #58 (line in Coconut source)
    float: "Double",  #59 (line in Coconut source)
    complex: "Complex Double",  #60 (line in Coconut source)
    str: "[Char]",  #61 (line in Coconut source)
    bytes: "ByteString",  #62 (line in Coconut source)
    type(None): "()",  #63 (line in Coconut source)
    _Fraction: "Rational",  #64 (line in Coconut source)
    T.Any: "Any"}  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _con_name(tycon: T.Any) -> str:  #69 (line in Coconut source)
    if tycon in _names:  #71 (line in Coconut source)
        return _names[tycon]  #71 (line in Coconut source)
    if (isinstance)(tycon, T.TypeVar):  #74 (line in Coconut source)
        return _coconut_tail_call_of(tycon.__name__.removeprefix("_coconut_typevar_").rstrip(  #72 (line in Coconut source)
                "_0123456789"  #73 (line in Coconut source)
            ).lower)()  #74 (line in Coconut source)
    if (isinstance)(tycon, type) and (issubclass)(tycon, _Mapping):  #75 (line in Coconut source)
        return "Map"  #75 (line in Coconut source)
    if (isinstance)(tycon, type) and (issubclass)(tycon, _Set):  #76 (line in Coconut source)
        return "Set"  #76 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(tycon, "__name__", repr(tycon))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_con_name)  #69 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _show_rep(d: int, rep: TypeRep) -> str:  #81 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(rep, TypeRep):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(rep)  #81 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #84 (line in Coconut source)
            _coconut_case_tycon_0 = rep.tycon  #84 (line in Coconut source)
            _coconut_case_args_0 = rep.args  #84 (line in Coconut source)
            if _coconut_case_tycon_0 is tuple:  #84 (line in Coconut source)
                return ("(" + ",".join((_show_rep(0, a) for a in _coconut_case_args_0)) + ")")  #85 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 1 and _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_tycon_1 = _coconut_sentinel  #87 (line in Coconut source)
            elem = rep.args[0]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            if _coconut_case_tycon_1 is list:  #87 (line in Coconut source)
                return "[" + _show_rep(0, elem) + "]"  #87 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 2 and _coconut.bool():  #88 (line in Coconut source)
            _coconut_case_tycon_2 = _coconut_sentinel  #88 (line in Coconut source)
            arg = rep.args[0]  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
            res = rep.args[1]  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
            if _coconut_case_tycon_2 is _Callable:  #88 (line in Coconut source)
                return _paren(  #88 (line in Coconut source)
                    d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #89 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 0 and _coconut.bool():  #91 (line in Coconut source)
            _coconut_case_tycon_3 = _coconut_sentinel  #91 (line in Coconut source)
            return _con_name(_coconut_case_tycon_3)  #91 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #92 (line in Coconut source)
            _coconut_case_tycon_4 = _coconut_case_args_1 = _coconut_sentinel  #92 (line in Coconut source)
            return _paren(  #92 (line in Coconut source)
                d > 10, " ".join([_con_name(_coconut_case_tycon_4),] + [_show_rep(11, a) for a in _coconut_case_args_1]))  #93 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('2 d, rep', {"d": 'int', "rep": 'TypeRep', "return": 'str'})  #81 (line in Coconut source)
    def _show_rep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TypeRep):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TypeRep and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, TypeRep, 'TypeRep', 2)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_1[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_1[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #84 (line in Coconut source)
                args = _coconut_match_set_name_args  #84 (line in Coconut source)
                if tycon is tuple:  #84 (line in Coconut source)

                    return ("(" + ",".join((_show_rep(0, a) for a in args)) + ")")  #85 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_0 = False  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TypeRep):  #87 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TypeRep and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, TypeRep, 'TypeRep', 2)  #87 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_3[0]  #87 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[1]  #87 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #87 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_4[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #87 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #87 (line in Coconut source)
                if tycon is list:  #87 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #87 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, TypeRep(tycon, (elem,)) if tycon is list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)

                    return "[" + _show_rep(0, elem) + "]"  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_check_0 = False  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, TypeRep):  #88 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is TypeRep and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, TypeRep, 'TypeRep', 2)  #88 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_6[0]  #88 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[1]  #88 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #88 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_7[0]  #88 (line in Coconut source)
                            _coconut_match_set_name_res = _coconut_match_temp_7[1]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                d = _coconut_match_set_name_d  #88 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #88 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #88 (line in Coconut source)
                res = _coconut_match_set_name_res  #88 (line in Coconut source)
                if tycon is _Callable:  #88 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #88 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, TypeRep(tycon, (arg, res)) if tycon is _Callable)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(  #88 (line in Coconut source)
                        d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #89 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TypeRep):  #91 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TypeRep and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, TypeRep, 'TypeRep', 2)  #91 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_9[0]  #91 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[1]  #91 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 0):  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #91 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #91 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, TypeRep(tycon, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                return _coconut_tail_call_of(_con_name)(tycon)  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TypeRep):  #92 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is TypeRep and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, TypeRep, 'TypeRep', 2)  #92 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_12[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_12[1]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                d = _coconut_match_set_name_d  #92 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #92 (line in Coconut source)
                args = _coconut_match_set_name_args  #92 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(  #92 (line in Coconut source)
                    d > 10, " ".join([_con_name(tycon),] + [_show_rep(11, a) for a in args]))  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_rep', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




def _paren(cond: bool, s: str) -> str:  #97 (line in Coconut source)
    return "(" + s + ")" if cond else s  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #97 (line in Coconut source)


class _Callable():  #100 (line in Coconut source)
    """The type constructor of function types (shown as ->)."""  #101 (line in Coconut source)


_any: TypeRep = TypeRep(T.Any)  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


def _fun_rep(params: T.List[TypeRep], result: TypeRep) -> TypeRep:  #107 (line in Coconut source)
    """The curried function type params[0] -> params[1] -> ... -> result."""  #108 (line in Coconut source)
    return reduce(lambda acc, p: TypeRep(_Callable, (p, acc)), reversed(params), result)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fun_rep)  #107 (line in Coconut source)


def typeRep(tp: T.Any) -> TypeRep:  #112 (line in Coconut source)
    """
    typeRep :: forall a. Typeable a => TypeRep a
    -- the TypeRep of a type, given as a class or a typing annotation:
    --  typeRep(T.List[int]) is [Integer], and typeRep(Just) is Maybe
    """  #117 (line in Coconut source)
    return (lambda u: _type_rep(T.get_origin(u), T.get_args(u), u))(unalias(tp))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRep)  #112 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def _type_rep(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> TypeRep:  #121 (line in Coconut source)

        _coconut_case_item_0 = args  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #123 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #123 (line in Coconut source)
            _coconut_case_origin_0 = origin  #123 (line in Coconut source)
            params = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            result = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            if _coconut_case_origin_0 is _abc_Callable and (isinstance)(params, list):  #126 (line in Coconut source)
                return _fun_rep([typeRep(p) for p in params], typeRep(result))  #128 (line in Coconut source)
        _coconut_case_item_1 = args  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #129 (line in Coconut source)
            _coconut_case_origin_1 = origin  #129 (line in Coconut source)
            elem = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            rest = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            if _coconut_case_origin_1 is tuple and rest is Ellipsis:  #132 (line in Coconut source)
                return TypeRep(list, (typeRep(elem),))  #133 (line in Coconut source)
        _coconut_case_origin_2 = origin  #134 (line in Coconut source)
        if _coconut_case_origin_2 is not None:  #134 (line in Coconut source)
            return TypeRep(  #134 (line in Coconut source)
                _canonical(_coconut_case_origin_2), tuple(map(typeRep, args)))  #135 (line in Coconut source)
        _coconut_case_item_2 = origin  #137 (line in Coconut source)
        if _coconut.bool():  #137 (line in Coconut source)
            assert _coconut_case_item_2 is None  #137 (line in Coconut source)
            _coconut_case_tp_0 = tp  #137 (line in Coconut source)
            if _coconut_case_tp_0 is None:  #137 (line in Coconut source)
                return TypeRep(type(None))  #137 (line in Coconut source)
        _coconut_case_item_3 = origin  #138 (line in Coconut source)
        _coconut_case_item_4 = tp  #138 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #138 (line in Coconut source)
        if _coconut.bool():  #138 (line in Coconut source)
            assert _coconut_case_item_3 is None  #138 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_0)  #138 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_4  #138 (line in Coconut source)
            return TypeRep(_canonical(_coconut_case_tp_1))  #138 (line in Coconut source)
        if origin is None:  #139 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #139 (line in Coconut source)
            return TypeRep(_coconut_case_tp_2)  #139 (line in Coconut source)


        raise _coconut.NotImplementedError  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'TypeRep'})  #121 (line in Coconut source)
    def _type_rep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_1:  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #123 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #123 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_13[0]  #123 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_13[1]  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #123 (line in Coconut source)
                params = _coconut_match_set_name_params  #123 (line in Coconut source)
                result = _coconut_match_set_name_result  #123 (line in Coconut source)
                if origin is _abc_Callable and (isinstance)(params, list):  #126 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #123 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (params, result), _ if origin is _abc_Callable and params `isinstance` list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)

                    return _coconut_tail_call_of(_fun_rep)([typeRep(p) for p in params], typeRep(result))  #128 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_1 = False  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #129 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #129 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_14[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #129 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #129 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
                if origin is tuple and rest is Ellipsis:  #132 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #129 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem, rest), _ if origin is tuple and rest is Ellipsis)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                    return TypeRep(list, (typeRep(elem),))  #133 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_1 = False  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #134 (line in Coconut source)
                args = _coconut_match_set_name_args  #134 (line in Coconut source)
                if origin is not None:  #134 (line in Coconut source)

                    return TypeRep(  #134 (line in Coconut source)
                        _canonical(origin), tuple(map(typeRep, args)))  #135 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut_match_check_1 = False  #134 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                if _coconut_match_args[0] is None:  #137 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #137 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_15  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #137 (line in Coconut source)
                if tp is None:  #137 (line in Coconut source)

                    return TypeRep(type(None))  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_1 = False  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                if _coconut_match_args[0] is None:  #138 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #138 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, type):  #138 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_16  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_1 = True  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #138 (line in Coconut source)

                return TypeRep(_canonical(tp))  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                if _coconut_match_args[0] is None:  #139 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #139 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_17  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #139 (line in Coconut source)

                return TypeRep(tp)  #139 (line in Coconut source)



        if _coconut_match_check_1 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_rep', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




def _canonical(cls: type) -> T.Any:  #142 (line in Coconut source)
    """The type constructor for cls: a union variant's union, or a container type's Haskell type."""  #143 (line in Coconut source)
    return (  #144 (line in Coconut source)
        union if (union := _union_of(cls)) is not None  #145 (line in Coconut source)
        # (data types are tuples, so they're Sequences too)
        else list if (issubclass)(cls, _Sequence) and not (issubclass)(cls, (  #147 (line in Coconut source)
            str, bytes, tuple))  #148 (line in Coconut source)
        else dict if (issubclass)(cls, _Mapping)  #150 (line in Coconut source)
        else frozenset if (issubclass)(cls, _Set)  #151 (line in Coconut source)
        else cls)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #142 (line in Coconut source)


def _arg_from_fields(x: T.Any, param: T.TypeVar) -> TypeRep:  #156 (line in Coconut source)
    """The type argument for param in x: the type of x's first field whose annotation is param."""  #157 (line in Coconut source)
    try:  #158 (line in Coconut source)
        hints = T.get_type_hints(type(x))  #159 (line in Coconut source)
    except Exception:  #160 (line in Coconut source)
        return _any  #161 (line in Coconut source)
    return next((  #162 (line in Coconut source)
            typeOf(getattr(x, name))  #164 (line in Coconut source)
            for name in getattr(x, "_fields", ())  #165 (line in Coconut source)
            if same_type(hints.get(name), param)),  #166 (line in Coconut source)
        _any)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg_from_fields)  #156 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _first_rep(xs: T.Any) -> TypeRep:  #172 (line in Coconut source)
    if xs:  #172 (line in Coconut source)
        return _coconut_tail_call_of(typeOf)(next(iter(xs)))  #172 (line in Coconut source)
    return _any  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_rep)  #172 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def typeOf(x: T.Any) -> TypeRep:  #175 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #175 (line in Coconut source)

        if _coconut.isinstance(x, bool):  #180 (line in Coconut source)
            _coconut_case_x_0 = x  #180 (line in Coconut source)
            return TypeRep(bool)  #180 (line in Coconut source)
        _coconut_case_item_5 = x  #181 (line in Coconut source)
        if _coconut.bool():  #181 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #181 (line in Coconut source)
            return TypeRep(tuple, tuple(map(typeOf, _coconut_case_x_1)))  #181 (line in Coconut source)
        _coconut_case_item_6 = x  #182 (line in Coconut source)
        if _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #182 (line in Coconut source)
            return TypeRep(type(_coconut_case_x_2))  #182 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #183 (line in Coconut source)
        if hasattr(_coconut_case_x_3, "_fields") and getattr(type(_coconut_case_x_3), "__parameters__", ()):  #183 (line in Coconut source)
            tycon = _canonical(type(_coconut_case_x_3))  #184 (line in Coconut source)
            return TypeRep(tycon, tuple((_arg_from_fields(_coconut_case_x_3, p) for p in tycon.__parameters__)))  #185 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #186 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #186 (line in Coconut source)
            k, v = next(iter(_coconut_case_x_4.items())) if _coconut_case_x_4 else (None, None)  #187 (line in Coconut source)
            return TypeRep(dict, (typeOf(k), typeOf(v)) if _coconut_case_x_4 else (_any, _any))  #188 (line in Coconut source)
        _coconut_case_item_7 = x  #189 (line in Coconut source)
        if _coconut.bool():  #189 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #189 (line in Coconut source)
            return TypeRep(_canonical(type(_coconut_case_x_5)), (_first_rep(_coconut_case_x_5),))  #189 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #190 (line in Coconut source)
        if callable(_coconut_case_x_6) and not isinstance(_coconut_case_x_6, type):  #190 (line in Coconut source)
            return _function_rep(_coconut_case_x_6)  #190 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #191 (line in Coconut source)
        return TypeRep(_canonical(type(_coconut_case_x_7)))  #191 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'TypeRep'})  #175 (line in Coconut source)
    def typeOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #175 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_2:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #180 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, bool):  #180 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)

                return TypeRep(bool)  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_19):  #181 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)

                return TypeRep(tuple, tuple(map(typeOf, x)))  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, (str, bytes)):  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)

                return TypeRep(type(x))  #182 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
                if hasattr(x, "_fields") and getattr(type(x), "__parameters__", ()):  #183 (line in Coconut source)

                    tycon = _canonical(type(x))  #184 (line in Coconut source)
                    return TypeRep(tycon, tuple((_arg_from_fields(x, p) for p in tycon.__parameters__)))  #185 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_2 = False  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #186 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _Mapping):  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                x = _coconut_match_set_name_x  #186 (line in Coconut source)

                k, v = next(iter(x.items())) if x else (None, None)  #187 (line in Coconut source)
                return TypeRep(dict, (typeOf(k), typeOf(v)) if x else (_any, _any))  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, (list, _Set)):  #189 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                x = _coconut_match_set_name_x  #189 (line in Coconut source)

                return TypeRep(_canonical(type(x)), (_first_rep(x),))  #189 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)
                if callable(x) and not isinstance(x, type):  #190 (line in Coconut source)

                    return _coconut_tail_call_of(_function_rep)(x)  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_2 = False  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return TypeRep(_canonical(type(x)))  #191 (line in Coconut source)



        if _coconut_match_check_2 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOf', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def _function_rep(func: T.Any) -> TypeRep:  #194 (line in Coconut source)
    """A function's type, from its annotations (Any where it has none)."""  #195 (line in Coconut source)
    import inspect as _inspect  #196 (line in Coconut source)
    try:  #197 (line in Coconut source)
        hints = T.get_type_hints(func)  #198 (line in Coconut source)
        params = _inspect.signature(func).parameters  #199 (line in Coconut source)
    except Exception:  #200 (line in Coconut source)
        return TypeRep(_Callable, (_any, _any))  #201 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)(  #202 (line in Coconut source)
        [typeRep(hints[p]) if p in hints else _any for p in params] or [  #203 (line in Coconut source)
            TypeRep(type(None)),],  #204 (line in Coconut source)
        typeRep(hints["return"]) if "return" in hints else _any)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_rep)  #194 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    def _matches(have: TypeRep, want: TypeRep) -> bool:  #210 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #210 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #210 (line in Coconut source)
            if _coconut.isinstance(have, TypeRep):  #210 (line in Coconut source)
                if _coconut.isinstance(want, TypeRep):  #210 (line in Coconut source)
                    pass  #210 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    _coconut.match_must_be_total(want)  #210 (line in Coconut source)
            else:  #210 (line in Coconut source)
                _coconut.match_must_be_total(have)  #210 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep):  #213 (line in Coconut source)
            _coconut_case_have_con_0 = have.tycon  #213 (line in Coconut source)
            if _coconut_case_have_con_0 is T.Any:  #213 (line in Coconut source)
                return True  #213 (line in Coconut source)
        if _coconut.isinstance(want, TypeRep):  #216 (line in Coconut source)
            _coconut_case_want_con_0 = want.tycon  #216 (line in Coconut source)
            if _coconut_case_want_con_0 is T.Any or (isinstance)(_coconut_case_want_con_0, T.TypeVar):  #216 (line in Coconut source)
                return True  #216 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep) and _coconut.isinstance(want, TypeRep):  #218 (line in Coconut source)
            _coconut_case_have_con_1 = _coconut_case_want_con_1 = _coconut_sentinel  #218 (line in Coconut source)
            have_args = have.args  #218 (line in Coconut source)
            want_args = want.args  #218 (line in Coconut source)
            return _coconut_case_have_con_1 == _coconut_case_want_con_1 and (  #219 (line in Coconut source)
                not want_args  #220 (line in Coconut source)
                or len(have_args) == len(want_args) and all(  #221 (line in Coconut source)
                    (_matches(h, w) for h, w in zip(have_args, want_args))))  #222 (line in Coconut source)


        raise _coconut.NotImplementedError  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @_coconut_match_params('2 have, want', {"have": 'TypeRep', "want": 'TypeRep', "return": 'bool'})  #210 (line in Coconut source)
    def _matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #210 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_3:  #213 (line in Coconut source)
            if _coconut_match_args_len == 2:  #213 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, TypeRep):  #213 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is TypeRep and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, TypeRep, 'TypeRep', 2)  #213 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_have_con = _coconut_match_temp_27[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_3 = True  #213 (line in Coconut source)
            if _coconut_match_check_3:  #213 (line in Coconut source)
                have_con = _coconut_match_set_name_have_con  #213 (line in Coconut source)
                if have_con is T.Any:  #213 (line in Coconut source)

                    return True  #213 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    _coconut_match_check_3 = False  #213 (line in Coconut source)

        if not _coconut_match_check_3:  #214 (line in Coconut source)
            if _coconut_match_args_len == 2:  #214 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, TypeRep):  #214 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is TypeRep and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, TypeRep, 'TypeRep', 2)  #214 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_match_temp_29[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                want_con = _coconut_match_set_name_want_con  #214 (line in Coconut source)
                if want_con is T.Any or (isinstance)(want_con, T.TypeVar):  #216 (line in Coconut source)

                    return True  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_3 = False  #214 (line in Coconut source)

        if not _coconut_match_check_3:  #218 (line in Coconut source)
            if _coconut_match_args_len == 2:  #218 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #218 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_30, TypeRep)) and (_coconut.isinstance(_coconut_match_temp_31, TypeRep)):  #218 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is TypeRep and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, TypeRep, 'TypeRep', 2)  #218 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is TypeRep and _coconut.len(_coconut_match_temp_31) == 2 else _coconut_match_data_fields(_coconut_match_temp_31, TypeRep, 'TypeRep', 2)  #218 (line in Coconut source)
                    if (_coconut_match_temp_32 is not None) and (_coconut_match_temp_33 is not None):  #218 (line in Coconut source)
                        _coconut_match_set_name_have_con = _coconut_match_temp_32[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_have_args = _coconut_match_temp_32[1]  #218 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_match_temp_33[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_want_args = _coconut_match_temp_33[1]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_3 = True  #218 (line in Coconut source)
            if _coconut_match_check_3:  #218 (line in Coconut source)
                have_con = _coconut_match_set_name_have_con  #218 (line in Coconut source)
                have_args = _coconut_match_set_name_have_args  #218 (line in Coconut source)
                want_con = _coconut_match_set_name_want_con  #218 (line in Coconut source)
                want_args = _coconut_match_set_name_want_args  #218 (line in Coconut source)

                return have_con == want_con and (  #219 (line in Coconut source)
                    not want_args  #220 (line in Coconut source)
                    or len(have_args) == len(want_args) and all(  #221 (line in Coconut source)
                        (_matches(h, w) for h, w in zip(have_args, want_args))))  #222 (line in Coconut source)



        if _coconut_match_check_3 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matches', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def cast(tp: TypeForm[_coconut_typevar_A_0], x: T.Any) -> Maybe[_coconut_typevar_A_0]:  #227 (line in Coconut source)
    """
    cast :: forall a b. (Typeable a, Typeable b) => a -> Maybe b
    -- Just(x) if x has type tp, else Nothing; e.g. cast(int, 1) == Just(1)
    --  and cast(str, 1) == Nothing
    """  #232 (line in Coconut source)
    if _matches(typeOf(x), typeRep(tp)):  #233 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #233 (line in Coconut source)
    return nothing  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cast)  #227 (line in Coconut source)


class Refl(_coconut.collections.namedtuple("Refl", ())):  #236 (line in Coconut source)
    """
    data a :~: b where Refl :: a :~: a
    -- the evidence eqT gives that two types are the same
    """  #240 (line in Coconut source)


    #: data (a :: k1) :~~: (b :: k2) where HRefl :: a :~~: a
    #: -- Python's types don't have kinds, so it's the same as Refl
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ()  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)

HRefl = Refl  #245 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def eqTypeRep(a: TypeRep, b: TypeRep) -> Maybe[Refl]:  #248 (line in Coconut source)
    """
    eqTypeRep :: TypeRep a -> TypeRep b -> Maybe (a :~~: b)
    """  #251 (line in Coconut source)
    if a == b:  #252 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #252 (line in Coconut source)
    return nothing  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqTypeRep)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def eqT(a: T.Any, b: T.Any) -> Maybe:  #255 (line in Coconut source)
    """
    eqT :: forall a b. (Typeable a, Typeable b) => Maybe (a :~: b)
    -- Just(Refl()) if a and b are the same type
    """  #259 (line in Coconut source)
    if typeRep(a) == typeRep(b):  #260 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #260 (line in Coconut source)
    return nothing  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqT)  #255 (line in Coconut source)


if TYPE_CHECKING:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def _tycon_name(rep: TypeRep) -> str:  #263 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #263 (line in Coconut source)
            if _coconut.isinstance(rep, TypeRep):  #263 (line in Coconut source)
                pass  #263 (line in Coconut source)
            else:  #263 (line in Coconut source)
                _coconut.match_must_be_total(rep)  #263 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #265 (line in Coconut source)
            _coconut_case_tycon_5 = rep.tycon  #265 (line in Coconut source)
            if _coconut_case_tycon_5 is list:  #265 (line in Coconut source)
                return "[]"  #265 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #266 (line in Coconut source)
            _coconut_case_tycon_6 = _coconut_sentinel  #266 (line in Coconut source)
            args = rep.args  #266 (line in Coconut source)
            if _coconut_case_tycon_6 is tuple:  #266 (line in Coconut source)
                return ("(" + "," * max(len(args) - 1, 0) + ")")  #267 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #269 (line in Coconut source)
            _coconut_case_tycon_7 = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_case_tycon_7 is _Callable:  #269 (line in Coconut source)
                return "FUN"  #269 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #270 (line in Coconut source)
            _coconut_case_tycon_8 = _coconut_sentinel  #270 (line in Coconut source)
            return _con_name(_coconut_case_tycon_8)  #270 (line in Coconut source)


        raise _coconut.NotImplementedError  #263 (line in Coconut source)
else:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    @_coconut_match_params('1 rep', {"rep": 'TypeRep', "return": 'str'})  #263 (line in Coconut source)
    def _tycon_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        if not _coconut_match_check_4:  #265 (line in Coconut source)
            if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, TypeRep):  #265 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is TypeRep and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, TypeRep, 'TypeRep', 2)  #265 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_35[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_4 = True  #265 (line in Coconut source)
            if _coconut_match_check_4:  #265 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #265 (line in Coconut source)
                if tycon is list:  #265 (line in Coconut source)

                    return "[]"  #265 (line in Coconut source)
                else:  #265 (line in Coconut source)
                    _coconut_match_check_4 = False  #265 (line in Coconut source)

        if not _coconut_match_check_4:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, TypeRep):  #266 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is TypeRep and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, TypeRep, 'TypeRep', 2)  #266 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_37[0]  #266 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_37[1]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #266 (line in Coconut source)
                args = _coconut_match_set_name_args  #266 (line in Coconut source)
                if tycon is tuple:  #266 (line in Coconut source)

                    return ("(" + "," * max(len(args) - 1, 0) + ")")  #267 (line in Coconut source)
                else:  #266 (line in Coconut source)
                    _coconut_match_check_4 = False  #266 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, TypeRep):  #269 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is TypeRep and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, TypeRep, 'TypeRep', 2)  #269 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_39[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #269 (line in Coconut source)
                if tycon is _Callable:  #269 (line in Coconut source)

                    return "FUN"  #269 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_4 = False  #269 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, TypeRep):  #270 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is TypeRep and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, TypeRep, 'TypeRep', 2)  #270 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_41[0]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #270 (line in Coconut source)

                return _coconut_tail_call_of(_con_name)(tycon)  #270 (line in Coconut source)



        if _coconut_match_check_4 is False:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tycon_name', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)




def typeRepTyCon(rep: TypeRep) -> TyCon:  #273 (line in Coconut source)
    """
    typeRepTyCon :: TypeRep -> TyCon
    """  #276 (line in Coconut source)
    return TyCon(_tycon_name(rep), getattr(rep.tycon, "__module__", "builtins"))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepTyCon)  #273 (line in Coconut source)


def typeRepArgs(rep: TypeRep) -> T.List[TypeRep]:  #280 (line in Coconut source)
    """
    typeRepArgs :: TypeRep -> [TypeRep]
    """  #283 (line in Coconut source)
    return list(rep.args)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepArgs)  #280 (line in Coconut source)


def splitTyConApp(rep: TypeRep) -> (_coconut.typing.Tuple[TyCon, T.List[TypeRep]]):  #287 (line in Coconut source)
    """
    splitTyConApp :: TypeRep -> (TyCon, [TypeRep])
    """  #290 (line in Coconut source)
    return (typeRepTyCon(rep), typeRepArgs(rep))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitTyConApp)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def funResultTy(fun: TypeRep, arg: TypeRep) -> Maybe:  #294 (line in Coconut source)
    """
    funResultTy :: TypeRep -> TypeRep -> Maybe TypeRep
    -- the result type of applying a function of type fun to an arg
    """  #298 (line in Coconut source)
    if fun.tycon is _Callable and _matches(arg, fun.args[0]):  #301 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fun.args[1])  #300 (line in Coconut source)
    return nothing  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funResultTy)  #294 (line in Coconut source)


def showsTypeRep(rep: TypeRep) -> T.Any:  #306 (line in Coconut source)
    """
    showsTypeRep :: TypeRep -> ShowS
    """  #309 (line in Coconut source)
    return lambda s: _show_rep(0, rep) + s  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsTypeRep)  #306 (line in Coconut source)


def tyConName(tycon: TyCon) -> str:  #313 (line in Coconut source)
    return tycon.tyConName  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConName)  #313 (line in Coconut source)


def tyConModule(tycon: TyCon) -> str:  #316 (line in Coconut source)
    return tycon.tyConModule  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConModule)  #316 (line in Coconut source)


heqT = eqT  #319 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def gcast(from_: T.Any, to: T.Any, x: T.Any) -> Maybe:  #322 (line in Coconut source)
    """
    gcast :: forall a b t. (Typeable a, Typeable b) => t a -> Maybe (t b)
    -- Just(x) if from_ and to are the same type (a value of type t(a), such
    --  as a function, often can't say what a is, so this takes both types)
    """  #327 (line in Coconut source)
    if typeRep(from_) == typeRep(to):  #328 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #328 (line in Coconut source)
    return nothing  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcast)  #322 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def mkFunTy(arg: TypeRep, res: TypeRep) -> TypeRep:  #331 (line in Coconut source)
    """
    mkFunTy :: TypeRep -> TypeRep -> TypeRep
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)([arg,], res)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFunTy)  #331 (line in Coconut source)


def tyConPackage(tycon: TyCon) -> str:  #338 (line in Coconut source)
    """
    tyConPackage :: TyCon -> String
    -- the top-level package of the type's module
    """  #342 (line in Coconut source)
    return tycon.tyConModule.partition(".")[0]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConPackage)  #338 (line in Coconut source)


def rnfTypeRep(rep: TypeRep) -> (_coconut.typing.Tuple[()]):  #346 (line in Coconut source)
    """
    rnfTypeRep :: TypeRep -> ()
    -- (Python has already evaluated rep)
    """  #350 (line in Coconut source)
    return ()  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnfTypeRep)  #346 (line in Coconut source)


__all__ = [  #354 (line in Coconut source)
    "TypeRep",  #355 (line in Coconut source)
    "TyCon",  #356 (line in Coconut source)
    "typeOf",  #357 (line in Coconut source)
    "typeRep",  #358 (line in Coconut source)
    "cast",  #359 (line in Coconut source)
    "eqT",  #360 (line in Coconut source)
    "Refl",  #361 (line in Coconut source)
    "typeRepTyCon",  #362 (line in Coconut source)
    "typeRepArgs",  #363 (line in Coconut source)
    "splitTyConApp",  #364 (line in Coconut source)
    "funResultTy",  #365 (line in Coconut source)
    "showsTypeRep",  #366 (line in Coconut source)
    "tyConName",  #367 (line in Coconut source)
    "tyConModule",  #368 (line in Coconut source)
    "HRefl",  #369 (line in Coconut source)
    "eqTypeRep",  #370 (line in Coconut source)
    "heqT",  #371 (line in Coconut source)
    "gcast",  #372 (line in Coconut source)
    "mkFunTy",  #373 (line in Coconut source)
    "tyConPackage",  #374 (line in Coconut source)
    "rnfTypeRep"]  #375 (line in Coconut source)
