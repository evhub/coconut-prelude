#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd44cedf

# Compiled with Coconut version 3.4.0-post_dev141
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
    if tycon in _names:  #70 (line in Coconut source)
        return _names[tycon]  #70 (line in Coconut source)
    if (isinstance)(tycon, T.TypeVar):  #73 (line in Coconut source)
        return _coconut_tail_call_of(tycon.__name__.removeprefix("_coconut_typevar_").rstrip(  #71 (line in Coconut source)
                "_0123456789"  #72 (line in Coconut source)
            ).lower)()  #73 (line in Coconut source)
    if (_coconut.isinstance)(tycon, type) and (issubclass)(tycon, _Mapping):  #74 (line in Coconut source)
        return "Map"  #74 (line in Coconut source)
    if (_coconut.isinstance)(tycon, type) and (issubclass)(tycon, _Set):  #75 (line in Coconut source)
        return "Set"  #75 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(tycon, "__name__", repr(tycon))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_con_name)  #69 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _show_rep(d: int, rep: TypeRep) -> str:  #80 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #80 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #80 (line in Coconut source)
            if _coconut.isinstance(rep, TypeRep):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(rep)  #80 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #83 (line in Coconut source)
            _coconut_case_tycon_0 = rep.tycon  #83 (line in Coconut source)
            _coconut_case_args_0 = rep.args  #83 (line in Coconut source)
            if _coconut_case_tycon_0 is tuple:  #83 (line in Coconut source)
                return ("(" + ",".join([_show_rep(0, a) for a in _coconut_case_args_0]) + ")")  #84 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 1 and _coconut.bool():  #86 (line in Coconut source)
            _coconut_case_tycon_1 = _coconut_sentinel  #86 (line in Coconut source)
            elem = rep.args[0]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            if _coconut_case_tycon_1 is list:  #86 (line in Coconut source)
                return "[" + _show_rep(0, elem) + "]"  #86 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 2 and _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_tycon_2 = _coconut_sentinel  #87 (line in Coconut source)
            arg = rep.args[0]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            res = rep.args[1]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            if _coconut_case_tycon_2 is _Callable:  #87 (line in Coconut source)
                return _paren(  #87 (line in Coconut source)
                    d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #88 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep) and _coconut.isinstance(rep.args, _coconut.abc.Sequence) and not _coconut.isinstance(rep.args, (_coconut.str, _coconut.bytes)) and _coconut.len(rep.args) == 0 and _coconut.bool():  #90 (line in Coconut source)
            _coconut_case_tycon_3 = _coconut_sentinel  #90 (line in Coconut source)
            return _con_name(_coconut_case_tycon_3)  #90 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #91 (line in Coconut source)
            _coconut_case_tycon_4 = _coconut_case_args_1 = _coconut_sentinel  #91 (line in Coconut source)
            return _paren(  #91 (line in Coconut source)
                d > 10, " ".join([_con_name(_coconut_case_tycon_4),] + [_show_rep(11, a) for a in _coconut_case_args_1]))  #92 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('2 d, rep', {"d": 'int', "rep": 'TypeRep', "return": 'str'})  #80 (line in Coconut source)
    def _show_rep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """A TypeRep in Haskell's syntax, parenthesized for precedence d (11 is a type argument)."""  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if not TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], TypeRep)) if _coconut_match_args_len == 2 else False  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, TypeRep)):  #83 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TypeRep and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, TypeRep, 'TypeRep', 2)  #83 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_1[1]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #83 (line in Coconut source)
                    args = _coconut_match_set_name_args  #83 (line in Coconut source)
                    if tycon is tuple:  #83 (line in Coconut source)

                        return ("(" + ",".join([_show_rep(0, a) for a in args]) + ")")  #84 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        _coconut_match_check_0 = False  #83 (line in Coconut source)
                        if not TYPE_CHECKING:  #83 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], TypeRep)) if _coconut_match_args_len == 2 else False  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #86 (line in Coconut source)
                if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #86 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, TypeRep)):  #86 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TypeRep and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, TypeRep, 'TypeRep', 2)  #86 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_3[0]  #86 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[1]  #86 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1):  #86 (line in Coconut source)
                                _coconut_match_set_name_elem = _coconut_match_temp_4[0]  #86 (line in Coconut source)
                                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                    _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #86 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #86 (line in Coconut source)
                    if tycon is list:  #86 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #86 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, TypeRep(tycon, (elem,)) if tycon is list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)

                        return "[" + _show_rep(0, elem) + "]"  #86 (line in Coconut source)
                    else:  #86 (line in Coconut source)
                        _coconut_match_check_0 = False  #86 (line in Coconut source)
                        if not TYPE_CHECKING:  #86 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], TypeRep)) if _coconut_match_args_len == 2 else False  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #87 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, TypeRep)):  #87 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is TypeRep and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, TypeRep, 'TypeRep', 2)  #87 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_6[0]  #87 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6[1]  #87 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #87 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_7[0]  #87 (line in Coconut source)
                                _coconut_match_set_name_res = _coconut_match_temp_7[1]  #87 (line in Coconut source)
                                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                    _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    d = _coconut_match_set_name_d  #87 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #87 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #87 (line in Coconut source)
                    res = _coconut_match_set_name_res  #87 (line in Coconut source)
                    if tycon is _Callable:  #87 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #87 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, TypeRep(tycon, (arg, res)) if tycon is _Callable)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)

                        return _coconut_tail_call_of(_paren)(  #87 (line in Coconut source)
                            d > 8, _show_rep(9, arg) + " -> " + _show_rep(8, res))  #88 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        _coconut_match_check_0 = False  #87 (line in Coconut source)
                        if not TYPE_CHECKING:  #87 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], TypeRep)) if _coconut_match_args_len == 2 else False  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #90 (line in Coconut source)
                if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #90 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, TypeRep)):  #90 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TypeRep and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, TypeRep, 'TypeRep', 2)  #90 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_9[0]  #90 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[1]  #90 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 0):  #90 (line in Coconut source)
                                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                    _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #90 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #90 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, TypeRep(tycon, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)

                    return _coconut_tail_call_of(_con_name)(tycon)  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #91 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("d" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #91 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, TypeRep)):  #91 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is TypeRep and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, TypeRep, 'TypeRep', 2)  #91 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_12[0]  #91 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_12[1]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    d = _coconut_match_set_name_d  #91 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #91 (line in Coconut source)
                    args = _coconut_match_set_name_args  #91 (line in Coconut source)

                    return _coconut_tail_call_of(_paren)(  #91 (line in Coconut source)
                        d > 10, " ".join([_con_name(tycon),] + [_show_rep(11, a) for a in args]))  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_rep', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def _paren(cond: bool, s: str) -> str:  #96 (line in Coconut source)
    return "(" + s + ")" if cond else s  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #96 (line in Coconut source)


class _Callable():  #99 (line in Coconut source)
    """The type constructor of function types (shown as ->)."""  #100 (line in Coconut source)


_any: TypeRep = TypeRep(T.Any)  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


def _fun_rep(params: T.List[TypeRep], result: TypeRep) -> TypeRep:  #106 (line in Coconut source)
    """The curried function type params[0] -> params[1] -> ... -> result."""  #107 (line in Coconut source)
    return reduce(lambda acc, p: TypeRep(_Callable, (p, acc)), reversed(params), result)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fun_rep)  #106 (line in Coconut source)


def typeRep(tp: T.Any) -> TypeRep:  #111 (line in Coconut source)
    """
    typeRep :: forall a. Typeable a => TypeRep a
    -- the TypeRep of a type, given as a class or a typing annotation:
    --  typeRep(T.List[int]) is [Integer], and typeRep(Just) is Maybe
    """  #116 (line in Coconut source)
    return (lambda u: _type_rep(T.get_origin(u), T.get_args(u), u))(unalias(tp))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRep)  #111 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _type_rep(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> TypeRep:  #120 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #122 (line in Coconut source)
        _coconut_case_item_0 = args  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #122 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #122 (line in Coconut source)
            _coconut_case_origin_0 = origin  #122 (line in Coconut source)
            params = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
            result = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #122 (line in Coconut source)
            if _coconut_case_origin_0 is _abc_Callable and (_coconut.isinstance)(params, list):  #126 (line in Coconut source)
                return _fun_rep([typeRep(p) for p in params], typeRep(result))  #128 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #129 (line in Coconut source)
        _coconut_case_item_1 = args  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #129 (line in Coconut source)
            _coconut_case_origin_1 = origin  #129 (line in Coconut source)
            elem = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            rest = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            if _coconut_case_origin_1 is tuple and rest is Ellipsis:  #133 (line in Coconut source)
                return TypeRep(list, (typeRep(elem),))  #134 (line in Coconut source)
        _coconut_case_origin_2 = origin  #135 (line in Coconut source)
        if _coconut_case_origin_2 is not None:  #135 (line in Coconut source)
            return TypeRep(  #135 (line in Coconut source)
                _canonical(_coconut_case_origin_2), tuple(map(typeRep, args)))  #136 (line in Coconut source)
        _coconut_case_item_2 = origin  #138 (line in Coconut source)
        if _coconut.bool():  #138 (line in Coconut source)
            assert _coconut_case_item_2 is None  #138 (line in Coconut source)
            _coconut_case_tp_0 = tp  #138 (line in Coconut source)
            if _coconut_case_tp_0 is None:  #138 (line in Coconut source)
                return TypeRep(type(None))  #138 (line in Coconut source)
        _coconut_case_item_3 = origin  #139 (line in Coconut source)
        _coconut_case_item_4 = tp  #139 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.bool():  #139 (line in Coconut source)
            assert _coconut_case_item_3 is None  #139 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_0)  #139 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_4  #139 (line in Coconut source)
            return TypeRep(_canonical(_coconut_case_tp_1))  #139 (line in Coconut source)
        if origin is None:  #140 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #140 (line in Coconut source)
            return TypeRep(_coconut_case_tp_2)  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'TypeRep'})  #120 (line in Coconut source)
    def _type_rep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #122 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #122 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_13[0]  #122 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_13[1]  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #122 (line in Coconut source)
                params = _coconut_match_set_name_params  #122 (line in Coconut source)
                result = _coconut_match_set_name_result  #122 (line in Coconut source)
                if origin is _abc_Callable and (_coconut.isinstance)(params, list):  #126 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #122 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (params, result), _, if origin is _abc_Callable and params `isinstance` list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

                    return _coconut_tail_call_of(_fun_rep)([typeRep(p) for p in params], typeRep(result))  #128 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_1 = False  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #129 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2):  #129 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_14[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #129 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #129 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
                if origin is tuple and rest is Ellipsis:  #133 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #129 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem, rest), _, if origin is tuple and rest is Ellipsis)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                    return TypeRep(list, (typeRep(elem),))  #134 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_1 = False  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #135 (line in Coconut source)
                args = _coconut_match_set_name_args  #135 (line in Coconut source)
                if origin is not None:  #135 (line in Coconut source)

                    return TypeRep(  #135 (line in Coconut source)
                        _canonical(origin), tuple(map(typeRep, args)))  #136 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_check_1 = False  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                if _coconut_match_args[0] is None:  #138 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #138 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_15  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_1 = True  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #138 (line in Coconut source)
                if tp is None:  #138 (line in Coconut source)

                    return TypeRep(type(None))  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    _coconut_match_check_1 = False  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                if _coconut_match_args[0] is None:  #139 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #139 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_16, type):  #139 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_16  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #139 (line in Coconut source)

                return TypeRep(_canonical(tp))  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                if _coconut_match_args[0] is None:  #140 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #140 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_17  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #140 (line in Coconut source)

                return TypeRep(tp)  #140 (line in Coconut source)



        if _coconut_match_check_1 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_rep', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




def _canonical(cls: type) -> T.Any:  #143 (line in Coconut source)
    """The type constructor for cls: a union variant's union, or a container type's Haskell type."""  #144 (line in Coconut source)
    return (  #145 (line in Coconut source)
        union if (union := _union_of(cls)) is not None  #146 (line in Coconut source)
        # (data types are tuples, so they're Sequences too)
        else list if (issubclass)(cls, _Sequence) and not (_coconut.issubclass)(cls, (  #148 (line in Coconut source)
            str, bytes, tuple))  #149 (line in Coconut source)
        else dict if (issubclass)(cls, _Mapping)  #151 (line in Coconut source)
        else frozenset if (issubclass)(cls, _Set)  #152 (line in Coconut source)
        else cls)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #143 (line in Coconut source)


def _arg_from_fields(x: T.Any, param: T.TypeVar) -> TypeRep:  #157 (line in Coconut source)
    """The type argument for param in x: the type of x's first field whose annotation is param."""  #158 (line in Coconut source)
    try:  #159 (line in Coconut source)
        hints = T.get_type_hints(type(x))  #160 (line in Coconut source)
    except Exception:  #161 (line in Coconut source)
        return _any  #162 (line in Coconut source)
    return next((  #163 (line in Coconut source)
            typeOf(getattr(x, name))  #165 (line in Coconut source)
            for name in getattr(x, "_fields", ())  #166 (line in Coconut source)
            if same_type(hints.get(name), param)),  #167 (line in Coconut source)
        _any)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg_from_fields)  #157 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _first_rep(xs: T.Any) -> TypeRep:  #173 (line in Coconut source)
    if xs:  #173 (line in Coconut source)
        return _coconut_tail_call_of(typeOf)(next(iter(xs)))  #173 (line in Coconut source)
    return _any  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_rep)  #173 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def typeOf(x: T.Any) -> TypeRep:  #176 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #176 (line in Coconut source)

        if _coconut.isinstance(x, bool):  #181 (line in Coconut source)
            _coconut_case_x_0 = x  #181 (line in Coconut source)
            return TypeRep(bool)  #181 (line in Coconut source)
        _coconut_case_item_5 = x  #182 (line in Coconut source)
        if _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #182 (line in Coconut source)
            return TypeRep(tuple, tuple(map(typeOf, _coconut_case_x_1)))  #182 (line in Coconut source)
        _coconut_case_item_6 = x  #183 (line in Coconut source)
        if _coconut.bool():  #183 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #183 (line in Coconut source)
            return TypeRep(type(_coconut_case_x_2))  #183 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #184 (line in Coconut source)
        if hasattr(_coconut_case_x_3, "_fields") and getattr(type(_coconut_case_x_3), "__parameters__", ()):  #184 (line in Coconut source)
            tycon = _canonical(type(_coconut_case_x_3))  #185 (line in Coconut source)
            return TypeRep(tycon, tuple((_arg_from_fields(_coconut_case_x_3, p) for p in tycon.__parameters__)))  #186 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #187 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #187 (line in Coconut source)
            k, v = next(iter(_coconut_case_x_4.items())) if _coconut_case_x_4 else (None, None)  #188 (line in Coconut source)
            return TypeRep(dict, (typeOf(k), typeOf(v)) if _coconut_case_x_4 else (_any, _any))  #189 (line in Coconut source)
        _coconut_case_item_7 = x  #190 (line in Coconut source)
        if _coconut.bool():  #190 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #190 (line in Coconut source)
            return TypeRep(_canonical(type(_coconut_case_x_5)), (_first_rep(_coconut_case_x_5),))  #190 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #191 (line in Coconut source)
        if callable(_coconut_case_x_6) and not _coconut.isinstance(_coconut_case_x_6, type):  #191 (line in Coconut source)
            return _function_rep(_coconut_case_x_6)  #191 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #192 (line in Coconut source)
        return TypeRep(_canonical(type(_coconut_case_x_7)))  #192 (line in Coconut source)


else:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'TypeRep'})  #176 (line in Coconut source)
    def typeOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
        """
    typeOf :: Typeable a => a -> TypeRep
    """  #176 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #176 (line in Coconut source)
        if not _coconut_match_check_2:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_18, bool):  #181 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)

                return TypeRep(bool)  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_19):  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)

                return TypeRep(tuple, tuple(map(typeOf, x)))  #182 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_20, (str, bytes)):  #183 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)

                return TypeRep(type(x))  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #184 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)
                if hasattr(x, "_fields") and getattr(type(x), "__parameters__", ()):  #184 (line in Coconut source)

                    tycon = _canonical(type(x))  #185 (line in Coconut source)
                    return TypeRep(tycon, tuple((_arg_from_fields(x, p) for p in tycon.__parameters__)))  #186 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_2 = False  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #187 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, _Mapping):  #187 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  #187 (line in Coconut source)

                k, v = next(iter(x.items())) if x else (None, None)  #188 (line in Coconut source)
                return TypeRep(dict, (typeOf(k), typeOf(v)) if x else (_any, _any))  #189 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #190 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, (list, _Set)):  #190 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)

                return TypeRep(_canonical(type(x)), (_first_rep(x),))  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)
                if callable(x) and not _coconut.isinstance(x, type):  #191 (line in Coconut source)

                    return _coconut_tail_call_of(_function_rep)(x)  #191 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_2 = False  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)

                return TypeRep(_canonical(type(x)))  #192 (line in Coconut source)



        if _coconut_match_check_2 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeOf', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)




@_coconut_tco  #195 (line in Coconut source)
def _function_rep(func: T.Any) -> TypeRep:  #195 (line in Coconut source)
    """A function's type, from its annotations (Any where it has none)."""  #196 (line in Coconut source)
    import inspect as _inspect  #197 (line in Coconut source)
    try:  #198 (line in Coconut source)
        hints = T.get_type_hints(func)  #199 (line in Coconut source)
        params = _inspect.signature(func).parameters  #200 (line in Coconut source)
    except Exception:  #201 (line in Coconut source)
        return TypeRep(_Callable, (_any, _any))  #202 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)(  #203 (line in Coconut source)
        [typeRep(hints[p]) if p in hints else _any for p in params] or [  #204 (line in Coconut source)
            TypeRep(type(None)),],  #205 (line in Coconut source)
        typeRep(hints["return"]) if "return" in hints else _any)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_rep)  #195 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    def _matches(have: TypeRep, want: TypeRep) -> bool:  #211 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #211 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #211 (line in Coconut source)
            if _coconut.isinstance(have, TypeRep):  #211 (line in Coconut source)
                if _coconut.isinstance(want, TypeRep):  #211 (line in Coconut source)
                    pass  #211 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    _coconut.match_must_be_total(want)  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(have)  #211 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep):  #214 (line in Coconut source)
            _coconut_case_have_con_0 = have.tycon  #214 (line in Coconut source)
            if _coconut_case_have_con_0 is T.Any:  #214 (line in Coconut source)
                return True  #214 (line in Coconut source)
        if _coconut.isinstance(want, TypeRep):  #217 (line in Coconut source)
            _coconut_case_want_con_0 = want.tycon  #218 (line in Coconut source)
            if _coconut_case_want_con_0 is T.Any or (isinstance)(_coconut_case_want_con_0, T.TypeVar):  #218 (line in Coconut source)
                return True  #218 (line in Coconut source)
        if _coconut.isinstance(have, TypeRep) and _coconut.isinstance(want, TypeRep):  #220 (line in Coconut source)
            _coconut_case_have_con_1 = _coconut_case_want_con_1 = _coconut_sentinel  #220 (line in Coconut source)
            have_args = have.args  #220 (line in Coconut source)
            want_args = want.args  #220 (line in Coconut source)
            return _coconut_case_have_con_1 == _coconut_case_want_con_1 and (  #221 (line in Coconut source)
                not want_args  #222 (line in Coconut source)
                or len(have_args) == len(want_args) and all(  #223 (line in Coconut source)
                    (_matches(h, w) for h, w in zip(have_args, want_args))))  #224 (line in Coconut source)


        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_match_params('2 have, want', {"have": 'TypeRep', "want": 'TypeRep', "return": 'bool'})  #211 (line in Coconut source)
    def _matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """Whether a value of type have can be used where want is expected (Any matches anything)."""  #211 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_3:  #214 (line in Coconut source)
            if _coconut_match_args_len == 2:  #214 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, TypeRep):  #214 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is TypeRep and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, TypeRep, 'TypeRep', 2)  #214 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_have_con = _coconut_match_temp_27[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                have_con = _coconut_match_set_name_have_con  #214 (line in Coconut source)
                if have_con is T.Any:  #214 (line in Coconut source)

                    return True  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_3 = False  #214 (line in Coconut source)

        if not _coconut_match_check_3:  #215 (line in Coconut source)
            if _coconut_match_args_len == 2:  #215 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, TypeRep):  #215 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is TypeRep and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, TypeRep, 'TypeRep', 2)  #215 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_match_temp_29[0]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_3 = True  #215 (line in Coconut source)
            if _coconut_match_check_3:  #215 (line in Coconut source)
                want_con = _coconut_match_set_name_want_con  #215 (line in Coconut source)
                if want_con is T.Any or (isinstance)(want_con, T.TypeVar):  #218 (line in Coconut source)

                    return True  #218 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut_match_check_3 = False  #215 (line in Coconut source)

        if not _coconut_match_check_3:  #220 (line in Coconut source)
            if _coconut_match_args_len == 2:  #220 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #220 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_30, TypeRep)) and (_coconut.isinstance(_coconut_match_temp_31, TypeRep)):  #220 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is TypeRep and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, TypeRep, 'TypeRep', 2)  #220 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is TypeRep and _coconut.len(_coconut_match_temp_31) == 2 else _coconut_match_data_fields(_coconut_match_temp_31, TypeRep, 'TypeRep', 2)  #220 (line in Coconut source)
                    if (_coconut_match_temp_32 is not None) and (_coconut_match_temp_33 is not None):  #220 (line in Coconut source)
                        _coconut_match_set_name_have_con = _coconut_match_temp_32[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_have_args = _coconut_match_temp_32[1]  #220 (line in Coconut source)
                        _coconut_match_set_name_want_con = _coconut_match_temp_33[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_want_args = _coconut_match_temp_33[1]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_3 = True  #220 (line in Coconut source)
            if _coconut_match_check_3:  #220 (line in Coconut source)
                have_con = _coconut_match_set_name_have_con  #220 (line in Coconut source)
                have_args = _coconut_match_set_name_have_args  #220 (line in Coconut source)
                want_con = _coconut_match_set_name_want_con  #220 (line in Coconut source)
                want_args = _coconut_match_set_name_want_args  #220 (line in Coconut source)

                return have_con == want_con and (  #221 (line in Coconut source)
                    not want_args  #222 (line in Coconut source)
                    or len(have_args) == len(want_args) and all(  #223 (line in Coconut source)
                        (_matches(h, w) for h, w in zip(have_args, want_args))))  #224 (line in Coconut source)



        if _coconut_match_check_3 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matches', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def cast(tp: TypeForm[_coconut_typevar_A_0], x: T.Any) -> Maybe[_coconut_typevar_A_0]:  #229 (line in Coconut source)
    """
    cast :: forall a b. (Typeable a, Typeable b) => a -> Maybe b
    -- Just(x) if x has type tp, else Nothing; e.g. cast(int, 1) == Just(1)
    --  and cast(str, 1) == Nothing
    """  #234 (line in Coconut source)
    if _matches(typeOf(x), typeRep(tp)):  #235 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #235 (line in Coconut source)
    return nothing  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cast)  #229 (line in Coconut source)


class Refl(_coconut.collections.namedtuple("Refl", ())):  #238 (line in Coconut source)
    """
    data a :~: b where Refl :: a :~: a
    -- the evidence eqT gives that two types are the same
    """  #242 (line in Coconut source)


    #: data (a :: k1) :~~: (b :: k2) where HRefl :: a :~~: a
    #: -- Python's types don't have kinds, so it's the same as Refl
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ()  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)

HRefl = Refl  #247 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def eqTypeRep(a: TypeRep, b: TypeRep) -> Maybe[Refl]:  #250 (line in Coconut source)
    """
    eqTypeRep :: TypeRep a -> TypeRep b -> Maybe (a :~~: b)
    """  #253 (line in Coconut source)
    if a == b:  #254 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #254 (line in Coconut source)
    return nothing  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqTypeRep)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def eqT(a: T.Any, b: T.Any) -> Maybe:  #257 (line in Coconut source)
    """
    eqT :: forall a b. (Typeable a, Typeable b) => Maybe (a :~: b)
    -- Just(Refl()) if a and b are the same type
    """  #261 (line in Coconut source)
    if typeRep(a) == typeRep(b):  #262 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Refl())  #262 (line in Coconut source)
    return nothing  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqT)  #257 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def _tycon_name(rep: TypeRep) -> str:  #265 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #265 (line in Coconut source)
            if _coconut.isinstance(rep, TypeRep):  #265 (line in Coconut source)
                pass  #265 (line in Coconut source)
            else:  #265 (line in Coconut source)
                _coconut.match_must_be_total(rep)  #265 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #267 (line in Coconut source)
            _coconut_case_tycon_5 = rep.tycon  #267 (line in Coconut source)
            if _coconut_case_tycon_5 is list:  #267 (line in Coconut source)
                return "[]"  #267 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #268 (line in Coconut source)
            _coconut_case_tycon_6 = _coconut_sentinel  #268 (line in Coconut source)
            args = rep.args  #268 (line in Coconut source)
            if _coconut_case_tycon_6 is tuple:  #268 (line in Coconut source)
                return ("(" + "," * max(len(args) - 1, 0) + ")")  #269 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #271 (line in Coconut source)
            _coconut_case_tycon_7 = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_case_tycon_7 is _Callable:  #271 (line in Coconut source)
                return "FUN"  #271 (line in Coconut source)
        if _coconut.isinstance(rep, TypeRep):  #272 (line in Coconut source)
            _coconut_case_tycon_8 = _coconut_sentinel  #272 (line in Coconut source)
            return _con_name(_coconut_case_tycon_8)  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('1 rep', {"rep": 'TypeRep', "return": 'str'})  #265 (line in Coconut source)
    def _tycon_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        if not _coconut_match_check_4:  #267 (line in Coconut source)
            if not TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], TypeRep)) if _coconut_match_args_len == 1 else False  #267 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #267 (line in Coconut source)
                if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #267 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_34, TypeRep)):  #267 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is TypeRep and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, TypeRep, 'TypeRep', 2)  #267 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #267 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_35[0]  #267 (line in Coconut source)
                            if not _coconut_match_kwargs:  #267 (line in Coconut source)
                                _coconut_match_check_4 = True  #267 (line in Coconut source)
                if _coconut_match_check_4:  #267 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #267 (line in Coconut source)
                    if tycon is list:  #267 (line in Coconut source)

                        return "[]"  #267 (line in Coconut source)
                    else:  #267 (line in Coconut source)
                        _coconut_match_check_4 = False  #267 (line in Coconut source)
                        if not TYPE_CHECKING:  #267 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], TypeRep)) if _coconut_match_args_len == 1 else False  #267 (line in Coconut source)

        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #268 (line in Coconut source)
                if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #268 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_36, TypeRep)):  #268 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is TypeRep and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, TypeRep, 'TypeRep', 2)  #268 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #268 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_37[0]  #268 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_37[1]  #268 (line in Coconut source)
                            if not _coconut_match_kwargs:  #268 (line in Coconut source)
                                _coconut_match_check_4 = True  #268 (line in Coconut source)
                if _coconut_match_check_4:  #268 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #268 (line in Coconut source)
                    args = _coconut_match_set_name_args  #268 (line in Coconut source)
                    if tycon is tuple:  #268 (line in Coconut source)

                        return ("(" + "," * max(len(args) - 1, 0) + ")")  #269 (line in Coconut source)
                    else:  #268 (line in Coconut source)
                        _coconut_match_check_4 = False  #268 (line in Coconut source)
                        if not TYPE_CHECKING:  #268 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], TypeRep)) if _coconut_match_args_len == 1 else False  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #271 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #271 (line in Coconut source)
                if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #271 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, TypeRep)):  #271 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is TypeRep and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, TypeRep, 'TypeRep', 2)  #271 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #271 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_39[0]  #271 (line in Coconut source)
                            if not _coconut_match_kwargs:  #271 (line in Coconut source)
                                _coconut_match_check_4 = True  #271 (line in Coconut source)
                if _coconut_match_check_4:  #271 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #271 (line in Coconut source)
                    if tycon is _Callable:  #271 (line in Coconut source)

                        return "FUN"  #271 (line in Coconut source)
                    else:  #271 (line in Coconut source)
                        _coconut_match_check_4 = False  #271 (line in Coconut source)
                        if not TYPE_CHECKING:  #271 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], TypeRep)) if _coconut_match_args_len == 1 else False  #271 (line in Coconut source)

        if not _coconut_match_check_4:  #272 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #272 (line in Coconut source)
                if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #272 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_40, TypeRep)):  #272 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is TypeRep and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, TypeRep, 'TypeRep', 2)  #272 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #272 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_41[0]  #272 (line in Coconut source)
                            if not _coconut_match_kwargs:  #272 (line in Coconut source)
                                _coconut_match_check_4 = True  #272 (line in Coconut source)
                if _coconut_match_check_4:  #272 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #272 (line in Coconut source)

                    return _coconut_tail_call_of(_con_name)(tycon)  #272 (line in Coconut source)



        if _coconut_match_check_4 is False:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tycon_name', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)




def typeRepTyCon(rep: TypeRep) -> TyCon:  #275 (line in Coconut source)
    """
    typeRepTyCon :: TypeRep -> TyCon
    """  #278 (line in Coconut source)
    return TyCon(_tycon_name(rep), getattr(rep.tycon, "__module__", "builtins"))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepTyCon)  #275 (line in Coconut source)


def typeRepArgs(rep: TypeRep) -> T.List[TypeRep]:  #282 (line in Coconut source)
    """
    typeRepArgs :: TypeRep -> [TypeRep]
    """  #285 (line in Coconut source)
    return list(rep.args)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeRepArgs)  #282 (line in Coconut source)


def splitTyConApp(rep: TypeRep) -> (_coconut.typing.Tuple[TyCon, T.List[TypeRep]]):  #289 (line in Coconut source)
    """
    splitTyConApp :: TypeRep -> (TyCon, [TypeRep])
    """  #292 (line in Coconut source)
    return (typeRepTyCon(rep), typeRepArgs(rep))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitTyConApp)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def funResultTy(fun: TypeRep, arg: TypeRep) -> Maybe:  #296 (line in Coconut source)
    """
    funResultTy :: TypeRep -> TypeRep -> Maybe TypeRep
    -- the result type of applying a function of type fun to an arg
    """  #300 (line in Coconut source)
    if fun.tycon is _Callable and _matches(arg, fun.args[0]):  #303 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fun.args[1])  #302 (line in Coconut source)
    return nothing  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(funResultTy)  #296 (line in Coconut source)


def showsTypeRep(rep: TypeRep) -> T.Any:  #308 (line in Coconut source)
    """
    showsTypeRep :: TypeRep -> ShowS
    """  #311 (line in Coconut source)
    return lambda s: _show_rep(0, rep) + s  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showsTypeRep)  #308 (line in Coconut source)


def tyConName(tycon: TyCon) -> str:  #315 (line in Coconut source)
    return tycon.tyConName  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConName)  #315 (line in Coconut source)


def tyConModule(tycon: TyCon) -> str:  #318 (line in Coconut source)
    return tycon.tyConModule  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConModule)  #318 (line in Coconut source)


heqT = eqT  #321 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def gcast(from_: T.Any, to: T.Any, x: T.Any) -> Maybe:  #324 (line in Coconut source)
    """
    gcast :: forall a b t. (Typeable a, Typeable b) => t a -> Maybe (t b)
    -- Just(x) if from_ and to are the same type (a value of type t(a), such
    --  as a function, often can't say what a is, so this takes both types)
    """  #329 (line in Coconut source)
    if typeRep(from_) == typeRep(to):  #330 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #330 (line in Coconut source)
    return nothing  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcast)  #324 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def mkFunTy(arg: TypeRep, res: TypeRep) -> TypeRep:  #333 (line in Coconut source)
    """
    mkFunTy :: TypeRep -> TypeRep -> TypeRep
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_fun_rep)([arg,], res)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFunTy)  #333 (line in Coconut source)


def tyConPackage(tycon: TyCon) -> str:  #340 (line in Coconut source)
    """
    tyConPackage :: TyCon -> String
    -- the top-level package of the type's module
    """  #344 (line in Coconut source)
    return tycon.tyConModule.partition(".")[0]  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyConPackage)  #340 (line in Coconut source)


def rnfTypeRep(rep: TypeRep) -> (_coconut.typing.Tuple[()]):  #348 (line in Coconut source)
    """
    rnfTypeRep :: TypeRep -> ()
    -- (Python has already evaluated rep)
    """  #352 (line in Coconut source)
    return ()  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rnfTypeRep)  #348 (line in Coconut source)


__all__ = [  #356 (line in Coconut source)
    "TypeRep",  #357 (line in Coconut source)
    "TyCon",  #358 (line in Coconut source)
    "typeOf",  #359 (line in Coconut source)
    "typeRep",  #360 (line in Coconut source)
    "cast",  #361 (line in Coconut source)
    "eqT",  #362 (line in Coconut source)
    "Refl",  #363 (line in Coconut source)
    "typeRepTyCon",  #364 (line in Coconut source)
    "typeRepArgs",  #365 (line in Coconut source)
    "splitTyConApp",  #366 (line in Coconut source)
    "funResultTy",  #367 (line in Coconut source)
    "showsTypeRep",  #368 (line in Coconut source)
    "tyConName",  #369 (line in Coconut source)
    "tyConModule",  #370 (line in Coconut source)
    "HRefl",  #371 (line in Coconut source)
    "eqTypeRep",  #372 (line in Coconut source)
    "heqT",  #373 (line in Coconut source)
    "gcast",  #374 (line in Coconut source)
    "mkFunTy",  #375 (line in Coconut source)
    "tyConPackage",  #376 (line in Coconut source)
    "rnfTypeRep"]  #377 (line in Coconut source)
