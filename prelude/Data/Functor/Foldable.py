#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd5df9a5

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Data/Functor/Foldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Foldable: recursion schemes (the recursion-schemes package).

A recursive type is the fixed point of a base functor: project unrolls one
layer of a value (Python lists project to ListF, non-negative ints to
Maybe, Data.Tree's Node to TreeF, and Fix(layer) to its layer), and embed
rolls one back up. The schemes fold (cata, para, histo), unfold (ana, apo),
or both (hylo) one layer at a time:

    union ExprF:
        data Lit(n)
        data Add(a, b)
        data Mul(a, b)
        with:
            def __fmap__(self, f) = match self:
                case Add(a, b) = Add(f(a), f(b))
                case Mul(a, b) = Mul(f(a), f(b))
                case Lit(n) = Lit(n)

    case def evalAlg:
        case(Add(a, b)) = a + b
        case(Mul(a, b)) = a * b
        case(Lit(n)) = n

    cata(evalAlg, Fix(Add(Fix(Lit(2)), Fix(Mul(Fix(Lit(3)), Fix(Lit(4))))))) == 14

Every scheme runs in constant stack space, whatever the depth: one pass
unrolls the structure into a flat table of layers whose children are
indices (with fmap), and a second pass folds the table from the leaves up.
A base functor's __fmap__ must call its function once on each child.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #33 (line in Coconut source)

from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #35 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.base.types import Right  #36 (line in Coconut source)
from prelude.Data.Tree import Node  #37 (line in Coconut source)


class Fix(_coconut.collections.namedtuple("Fix", ('unFix',))):  #40 (line in Coconut source)
    """
    newtype Fix f = Fix {unFix :: f (Fix f)}
    """  #43 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('unFix',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unFix,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

unFix = ((lambda _coconut_obj: _coconut_obj.unFix) if TYPE_CHECKING else _coconut.operator.attrgetter("unFix"))  #46 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
class _coconut_union_ListF(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    data ListF a b = Nil | Cons a b
    -- the base functor of lists: fmap maps over the tail
    """  #53 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_union_variants = ('Nil', 'Cons')  #49 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def __fmap__(self: ListF[_coconut_typevar_A_0], func: T.Any) -> ListF:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        _coconut_case_match_to_0 = self  #58 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            h = _coconut_sentinel  #59 (line in Coconut source)
            t = _coconut_sentinel  #59 (line in Coconut source)
        _coconut_match_temp_0 = Cons  #59 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #59 (line in Coconut source)
        _coconut_case_match_check_0 = True  #59 (line in Coconut source)
        if _coconut_case_match_check_0:  #59 (line in Coconut source)
            _coconut_case_match_check_0 = False  #59 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #59 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #59 (line in Coconut source)
                if (_coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, Cons)):  #59 (line in Coconut source)
                    if TYPE_CHECKING:  #59 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0  #59 (line in Coconut source)
                    else:  #59 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #59 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_2) >= 2:  #59 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_2[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_2[1]  #59 (line in Coconut source)
                        _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 2  #59 (line in Coconut source)
                        if _coconut_match_temp_3:  #59 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_case_match_check_0:  #59 (line in Coconut source)
                    if _coconut_match_set_name_h is not _coconut_sentinel:  #59 (line in Coconut source)
                        h = _coconut_match_set_name_h  #59 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #59 (line in Coconut source)
                        t = _coconut_match_set_name_t  #59 (line in Coconut source)

            if not _coconut_case_match_check_0:  #59 (line in Coconut source)
                if (not _coconut_match_temp_1) and (_coconut.isinstance(_coconut_case_match_to_0, Cons)):  #59 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_self_match(Cons, _coconut_case_match_to_0)  # type: _coconut.bool  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_case_match_check_0:  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #59 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #59 (line in Coconut source)
                        if _coconut_match_temp_4:  #59 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports 1)")  #59 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #59 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #59 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #59 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #59 (line in Coconut source)
                        if not _coconut_match_temp_4:  #59 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(Cons, '__match_args__', ())  # type: _coconut.typing.Any  #59 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #59 (line in Coconut source)
                                raise _coconut.TypeError("Cons.__match_args__ must be a tuple")  #59 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 2:  #59 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #59 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #59 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[1], _coconut_sentinel)  #59 (line in Coconut source)
                            if (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut_match_temp_7 is not _coconut_sentinel):  #59 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_6  #59 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_7  #59 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #59 (line in Coconut source)
                        if _coconut_case_match_check_0:  #59 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #59 (line in Coconut source)
                                h = _coconut_match_set_name_h  #59 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #59 (line in Coconut source)
                                t = _coconut_match_set_name_t  #59 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
            return _coconut_tail_call(Cons, h, func(t))  #59 (line in Coconut source)
        return _coconut_tail_call(Nil)  #60 (line in Coconut source)



_coconut_union_ListF.__name__ = _coconut_union_ListF.__qualname__ = _coconut_py_str('ListF')  #49 (line in Coconut source)
class Nil(_coconut_union_ListF[_coconut_typevar_A_0], _coconut.collections.namedtuple("Nil", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields_Cons(_coconut.typing.Tuple['_coconut_typevar_A_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #55 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_0', tail: 'T.Any'):  #55 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_0':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def tail(self) -> 'T.Any':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields_Cons(_coconut.typing.NamedTuple("Cons", [("head", '_coconut_typevar_A_0'), ("tail", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class Cons(_coconut_union_ListF[_coconut_typevar_A_0], _coconut_data_fields_Cons[_coconut_typevar_A_0], _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    ListF = _coconut.typing.Union[Nil[_coconut_typevar_A_0], Cons[_coconut_typevar_A_0]]  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    ListF = _coconut_union_ListF  #49 (line in Coconut source)

class NodeF(_coconut.typing.NamedTuple("NodeF", [("rootLabel", '_coconut.typing.Any'), ("subForest", '_coconut.typing.Sequence[T.Any]')])):  #63 (line in Coconut source)
    """
    data TreeF a b = NodeF {rootLabel :: a, subForest :: [b]}
    -- the base functor of Data.Tree's rose trees
    """  #67 (line in Coconut source)

    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('rootLabel', 'subForest')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootLabel, subForest,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    @_coconut_tco  #69 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> NodeF:  #69 (line in Coconut source)
        return _coconut_tail_call(NodeF, self.rootLabel, tuple((func(t) for t in self.subForest)))  #70 (line in Coconut source)



TreeF = NodeF  #73 (line in Coconut source)


def _is_sequence(t: T.Any) -> bool:  #76 (line in Coconut source)
    """Whether t is a Haskell list: a list, str, or plain tuple (not a data type)."""  #77 (line in Coconut source)
    return (isinstance)(t, (list, str)) or _is_plain_tuple(t)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_sequence)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def project(t: T.Any) -> T.Any:  #81 (line in Coconut source)
    """
    project :: Recursive t => t -> Base t t
    -- unrolls one layer: Fix(layer) to layer, a list (or str or tuple) to
    --  ListF, an int n >= 0 to Maybe (Nothing for 0, Just(n - 1) otherwise),
    --  a Data.Tree Node to NodeF, or anything with a __project__ method
    """  #87 (line in Coconut source)
    _coconut_case_match_to_1 = t  #88 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        layer = _coconut_sentinel  #89 (line in Coconut source)
    _coconut_match_temp_8 = Fix  #89 (line in Coconut source)
    _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #89 (line in Coconut source)
    _coconut_case_match_check_1 = True  #89 (line in Coconut source)
    if _coconut_case_match_check_1:  #89 (line in Coconut source)
        _coconut_case_match_check_1 = False  #89 (line in Coconut source)
        if not _coconut_case_match_check_1:  #89 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #89 (line in Coconut source)
            if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_1, Fix)):  #89 (line in Coconut source)
                if TYPE_CHECKING:  #89 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_1  #89 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #89 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_10) >= 1:  #89 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_match_temp_10[0]  #89 (line in Coconut source)
                    _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #89 (line in Coconut source)
                    if _coconut_match_temp_11:  #89 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_case_match_check_1:  #89 (line in Coconut source)
                if _coconut_match_set_name_layer is not _coconut_sentinel:  #89 (line in Coconut source)
                    layer = _coconut_match_set_name_layer  #89 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #89 (line in Coconut source)
            if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_1, Fix)):  #89 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_self_match(Fix, _coconut_case_match_to_1)  # type: _coconut.bool  #89 (line in Coconut source)
                _coconut_case_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_case_match_check_1:  #89 (line in Coconut source)
                _coconut_case_match_check_1 = False  #89 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #89 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_sentinel  #89 (line in Coconut source)
                    if _coconut_match_temp_12:  #89 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_case_match_to_1  #89 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #89 (line in Coconut source)
                    if _coconut_case_match_check_1:  #89 (line in Coconut source)
                        if _coconut_match_set_name_layer is not _coconut_sentinel:  #89 (line in Coconut source)
                            layer = _coconut_match_set_name_layer  #89 (line in Coconut source)

                if not _coconut_case_match_check_1:  #89 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_sentinel  #89 (line in Coconut source)
                    if not _coconut_match_temp_12:  #89 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(Fix, '__match_args__', ())  # type: _coconut.typing.Any  #89 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #89 (line in Coconut source)
                            raise _coconut.TypeError("Fix.__match_args__ must be a tuple")  #89 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_13) < 1:  #89 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Fix' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #89 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_13[0], _coconut_sentinel)  #89 (line in Coconut source)
                        if _coconut_match_temp_14 is not _coconut_sentinel:  #89 (line in Coconut source)
                            _coconut_match_set_name_layer = _coconut_match_temp_14  #89 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #89 (line in Coconut source)
                    if _coconut_case_match_check_1:  #89 (line in Coconut source)
                        if _coconut_match_set_name_layer is not _coconut_sentinel:  #89 (line in Coconut source)
                            layer = _coconut_match_set_name_layer  #89 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #89 (line in Coconut source)
        return layer  #90 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #91 (line in Coconut source)
        _coconut_case_match_check_1 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_1 and not (hasattr(t, "__project__")):  #91 (line in Coconut source)
            _coconut_case_match_check_1 = False  #91 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                assert hasattr(t, "__project__")  #91 (line in Coconut source)
            return _coconut_tail_call(t.__project__)  #92 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #93 (line in Coconut source)
        _coconut_case_match_check_1 = True  #93 (line in Coconut source)
        if _coconut_case_match_check_1 and not (_is_sequence(t)):  #93 (line in Coconut source)
            _coconut_case_match_check_1 = False  #93 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                assert _is_sequence(t)  #93 (line in Coconut source)
            if t:  #94 (line in Coconut source)
                return _coconut_tail_call(Cons, t[0], t[1:])  #94 (line in Coconut source)
            return _coconut_tail_call(Nil)  #94 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #95 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, int):  #95 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_self_match(int, _coconut_case_match_to_1)  # type: _coconut.bool  #95 (line in Coconut source)
            _coconut_case_match_check_1 = True  #95 (line in Coconut source)
        if _coconut_case_match_check_1:  #95 (line in Coconut source)
            _coconut_case_match_check_1 = False  #95 (line in Coconut source)
            if not _coconut_case_match_check_1:  #95 (line in Coconut source)
                if _coconut_match_temp_15:  #95 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #95 (line in Coconut source)

            if not _coconut_case_match_check_1:  #95 (line in Coconut source)
                if not _coconut_match_temp_15:  #95 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #95 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple):  #95 (line in Coconut source)
                        raise _coconut.TypeError("int.__match_args__ must be a tuple")  #95 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_16) < 0:  #95 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_16),))  #95 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #95 (line in Coconut source)


        if _coconut_case_match_check_1 and not (t >= 0):  #95 (line in Coconut source)
            _coconut_case_match_check_1 = False  #95 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                assert t >= 0  #95 (line in Coconut source)
            if t:  #96 (line in Coconut source)
                return _coconut_tail_call(Just, t - 1)  #96 (line in Coconut source)
            return nothing  #96 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            label = _coconut_sentinel  #97 (line in Coconut source)
            children = _coconut_sentinel  #97 (line in Coconut source)
        _coconut_match_temp_17 = Node  #97 (line in Coconut source)
        _coconut_match_temp_18 = _coconut.getattr(_coconut_match_temp_17, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_17)  #97 (line in Coconut source)
        _coconut_case_match_check_1 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_1:  #97 (line in Coconut source)
            _coconut_case_match_check_1 = False  #97 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_sentinel  #97 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #97 (line in Coconut source)
                if (_coconut_match_temp_18) and (_coconut.isinstance(_coconut_case_match_to_1, Node)):  #97 (line in Coconut source)
                    if TYPE_CHECKING:  #97 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_case_match_to_1  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #97 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_19) >= 2:  #97 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_19[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_19[1]  #97 (line in Coconut source)
                        _coconut_match_temp_20 = (_coconut.len(_coconut_match_temp_19) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_19) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_19[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_19) == 2  #97 (line in Coconut source)
                        if _coconut_match_temp_20:  #97 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_case_match_check_1:  #97 (line in Coconut source)
                    if _coconut_match_set_name_label is not _coconut_sentinel:  #97 (line in Coconut source)
                        label = _coconut_match_set_name_label  #97 (line in Coconut source)
                    if _coconut_match_set_name_children is not _coconut_sentinel:  #97 (line in Coconut source)
                        children = _coconut_match_set_name_children  #97 (line in Coconut source)

            if not _coconut_case_match_check_1:  #97 (line in Coconut source)
                if (not _coconut_match_temp_18) and (_coconut.isinstance(_coconut_case_match_to_1, Node)):  #97 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_self_match(Node, _coconut_case_match_to_1)  # type: _coconut.bool  #97 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_case_match_check_1:  #97 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #97 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #97 (line in Coconut source)
                        if _coconut_match_temp_21:  #97 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Node' only supports 1)")  #97 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #97 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #97 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_sentinel  #97 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_sentinel  #97 (line in Coconut source)
                        if not _coconut_match_temp_21:  #97 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut.getattr(Node, '__match_args__', ())  # type: _coconut.typing.Any  #97 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple):  #97 (line in Coconut source)
                                raise _coconut.TypeError("Node.__match_args__ must be a tuple")  #97 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_22) < 2:  #97 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Node' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #97 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_22[0], _coconut_sentinel)  #97 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_22[1], _coconut_sentinel)  #97 (line in Coconut source)
                            if (_coconut_match_temp_23 is not _coconut_sentinel) and (_coconut_match_temp_24 is not _coconut_sentinel):  #97 (line in Coconut source)
                                _coconut_match_set_name_label = _coconut_match_temp_23  #97 (line in Coconut source)
                                _coconut_match_set_name_children = _coconut_match_temp_24  #97 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #97 (line in Coconut source)
                        if _coconut_case_match_check_1:  #97 (line in Coconut source)
                            if _coconut_match_set_name_label is not _coconut_sentinel:  #97 (line in Coconut source)
                                label = _coconut_match_set_name_label  #97 (line in Coconut source)
                            if _coconut_match_set_name_children is not _coconut_sentinel:  #97 (line in Coconut source)
                                children = _coconut_match_set_name_children  #97 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #97 (line in Coconut source)
            return _coconut_tail_call(NodeF, label, tuple(children))  #98 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #99 (line in Coconut source)
        raise TypeError("no base functor for " + repr(t))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(project)  #81 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def embed(layer: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    embed :: Corecursive t => Base t t -> t
    -- rolls one layer back up: ListF to a list, Maybe to an int, NodeF to
    --  a Data.Tree Node, anything with an __embed__ method by that method,
    --  and any other layer to Fix(layer)
    """  #109 (line in Coconut source)
    _coconut_case_match_to_2 = layer  #110 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #111 (line in Coconut source)
    _coconut_match_temp_25 = Nil  #111 (line in Coconut source)
    _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_25, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_25)  #111 (line in Coconut source)
    _coconut_case_match_check_2 = True  #111 (line in Coconut source)
    if _coconut_case_match_check_2:  #111 (line in Coconut source)
        _coconut_case_match_check_2 = False  #111 (line in Coconut source)
        if not _coconut_case_match_check_2:  #111 (line in Coconut source)
            if (_coconut_match_temp_26) and (_coconut.isinstance(_coconut_case_match_to_2, Nil)):  #111 (line in Coconut source)
                _coconut_match_temp_27 = (_coconut_tuple_len(_coconut_case_match_to_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_2, i) == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_2) == 0  #111 (line in Coconut source)
                if _coconut_match_temp_27:  #111 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #111 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #111 (line in Coconut source)
            if (not _coconut_match_temp_26) and (_coconut.isinstance(_coconut_case_match_to_2, Nil)):  #111 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_self_match(Nil, _coconut_case_match_to_2)  # type: _coconut.bool  #111 (line in Coconut source)
                _coconut_case_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_2:  #111 (line in Coconut source)
                _coconut_case_match_check_2 = False  #111 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #111 (line in Coconut source)
                    if _coconut_match_temp_28:  #111 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #111 (line in Coconut source)

                if not _coconut_case_match_check_2:  #111 (line in Coconut source)
                    if not _coconut_match_temp_28:  #111 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.getattr(Nil, '__match_args__', ())  # type: _coconut.typing.Any  #111 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple):  #111 (line in Coconut source)
                            raise _coconut.TypeError("Nil.__match_args__ must be a tuple")  #111 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_29) < 0:  #111 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nil' only supports %s)" % (_coconut.len(_coconut_match_temp_29),))  #111 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #111 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #111 (line in Coconut source)
        return []  #112 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            h = _coconut_sentinel  #113 (line in Coconut source)
            t = _coconut_sentinel  #113 (line in Coconut source)
        _coconut_match_temp_30 = Cons  #113 (line in Coconut source)
        _coconut_match_temp_31 = _coconut.getattr(_coconut_match_temp_30, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_30)  #113 (line in Coconut source)
        _coconut_case_match_check_2 = True  #113 (line in Coconut source)
        if _coconut_case_match_check_2:  #113 (line in Coconut source)
            _coconut_case_match_check_2 = False  #113 (line in Coconut source)
            if not _coconut_case_match_check_2:  #113 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #113 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #113 (line in Coconut source)
                if (_coconut_match_temp_31) and (_coconut.isinstance(_coconut_case_match_to_2, Cons)):  #113 (line in Coconut source)
                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_case_match_to_2  #113 (line in Coconut source)
                    else:  #113 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #113 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_32) >= 2:  #113 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_32[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_32[1]  #113 (line in Coconut source)
                        _coconut_match_temp_33 = (_coconut.len(_coconut_match_temp_32) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_32) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_32[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_32) == 2  #113 (line in Coconut source)
                        if _coconut_match_temp_33:  #113 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #113 (line in Coconut source)
                if _coconut_case_match_check_2:  #113 (line in Coconut source)
                    if _coconut_match_set_name_h is not _coconut_sentinel:  #113 (line in Coconut source)
                        h = _coconut_match_set_name_h  #113 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #113 (line in Coconut source)
                        t = _coconut_match_set_name_t  #113 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #113 (line in Coconut source)
                if (not _coconut_match_temp_31) and (_coconut.isinstance(_coconut_case_match_to_2, Cons)):  #113 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_self_match(Cons, _coconut_case_match_to_2)  # type: _coconut.bool  #113 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #113 (line in Coconut source)
                if _coconut_case_match_check_2:  #113 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #113 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #113 (line in Coconut source)
                        if _coconut_match_temp_34:  #113 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports 1)")  #113 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #113 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #113 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #113 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #113 (line in Coconut source)
                        if not _coconut_match_temp_34:  #113 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut.getattr(Cons, '__match_args__', ())  # type: _coconut.typing.Any  #113 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_35, _coconut.tuple):  #113 (line in Coconut source)
                                raise _coconut.TypeError("Cons.__match_args__ must be a tuple")  #113 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_35) < 2:  #113 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports %s)" % (_coconut.len(_coconut_match_temp_35),))  #113 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_35[0], _coconut_sentinel)  #113 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_35[1], _coconut_sentinel)  #113 (line in Coconut source)
                            if (_coconut_match_temp_36 is not _coconut_sentinel) and (_coconut_match_temp_37 is not _coconut_sentinel):  #113 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_36  #113 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_37  #113 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #113 (line in Coconut source)
                        if _coconut_case_match_check_2:  #113 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #113 (line in Coconut source)
                                h = _coconut_match_set_name_h  #113 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #113 (line in Coconut source)
                                t = _coconut_match_set_name_t  #113 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #113 (line in Coconut source)
            return [h,] + list(t)  #114 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            n = _coconut_sentinel  #115 (line in Coconut source)
        _coconut_match_temp_38 = Just  #115 (line in Coconut source)
        _coconut_match_temp_39 = _coconut.getattr(_coconut_match_temp_38, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_38)  #115 (line in Coconut source)
        _coconut_case_match_check_2 = True  #115 (line in Coconut source)
        if _coconut_case_match_check_2:  #115 (line in Coconut source)
            _coconut_case_match_check_2 = False  #115 (line in Coconut source)
            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #115 (line in Coconut source)
                if (_coconut_match_temp_39) and (_coconut.isinstance(_coconut_case_match_to_2, Just)):  #115 (line in Coconut source)
                    if TYPE_CHECKING:  #115 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_case_match_to_2  #115 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #115 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_40) >= 1:  #115 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_40[0]  #115 (line in Coconut source)
                        _coconut_match_temp_41 = (_coconut.len(_coconut_match_temp_40) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_40) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_40[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_40) == 1  #115 (line in Coconut source)
                        if _coconut_match_temp_41:  #115 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #115 (line in Coconut source)
                if _coconut_case_match_check_2:  #115 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #115 (line in Coconut source)
                        n = _coconut_match_set_name_n  #115 (line in Coconut source)

            if not _coconut_case_match_check_2:  #115 (line in Coconut source)
                if (not _coconut_match_temp_39) and (_coconut.isinstance(_coconut_case_match_to_2, Just)):  #115 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_self_match(Just, _coconut_case_match_to_2)  # type: _coconut.bool  #115 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #115 (line in Coconut source)
                if _coconut_case_match_check_2:  #115 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #115 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #115 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #115 (line in Coconut source)
                        if _coconut_match_temp_42:  #115 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_2  #115 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #115 (line in Coconut source)
                        if _coconut_case_match_check_2:  #115 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #115 (line in Coconut source)
                                n = _coconut_match_set_name_n  #115 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #115 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #115 (line in Coconut source)
                        if not _coconut_match_temp_42:  #115 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #115 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_43, _coconut.tuple):  #115 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #115 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_43) < 1:  #115 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_43),))  #115 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_43[0], _coconut_sentinel)  #115 (line in Coconut source)
                            if _coconut_match_temp_44 is not _coconut_sentinel:  #115 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_44  #115 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #115 (line in Coconut source)
                        if _coconut_case_match_check_2:  #115 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #115 (line in Coconut source)
                                n = _coconut_match_set_name_n  #115 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #115 (line in Coconut source)
            return n + 1  #116 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #117 (line in Coconut source)
        _coconut_case_match_check_2 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_2 and not (layer == nothing):  #117 (line in Coconut source)
            _coconut_case_match_check_2 = False  #117 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                assert layer == nothing  #117 (line in Coconut source)
            return 0  #118 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            label = _coconut_sentinel  #119 (line in Coconut source)
            children = _coconut_sentinel  #119 (line in Coconut source)
        _coconut_match_temp_45 = NodeF  #119 (line in Coconut source)
        _coconut_match_temp_46 = _coconut.getattr(_coconut_match_temp_45, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_45)  #119 (line in Coconut source)
        _coconut_case_match_check_2 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_2:  #119 (line in Coconut source)
            _coconut_case_match_check_2 = False  #119 (line in Coconut source)
            if not _coconut_case_match_check_2:  #119 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_sentinel  #119 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #119 (line in Coconut source)
                if (_coconut_match_temp_46) and (_coconut.isinstance(_coconut_case_match_to_2, NodeF)):  #119 (line in Coconut source)
                    if TYPE_CHECKING:  #119 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_case_match_to_2  #119 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #119 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_47) >= 2:  #119 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_47[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_47[1]  #119 (line in Coconut source)
                        _coconut_match_temp_48 = (_coconut.len(_coconut_match_temp_47) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_47) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_47[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_47) == 2  #119 (line in Coconut source)
                        if _coconut_match_temp_48:  #119 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #119 (line in Coconut source)
                if _coconut_case_match_check_2:  #119 (line in Coconut source)
                    if _coconut_match_set_name_label is not _coconut_sentinel:  #119 (line in Coconut source)
                        label = _coconut_match_set_name_label  #119 (line in Coconut source)
                    if _coconut_match_set_name_children is not _coconut_sentinel:  #119 (line in Coconut source)
                        children = _coconut_match_set_name_children  #119 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #119 (line in Coconut source)
                if (not _coconut_match_temp_46) and (_coconut.isinstance(_coconut_case_match_to_2, NodeF)):  #119 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_self_match(NodeF, _coconut_case_match_to_2)  # type: _coconut.bool  #119 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #119 (line in Coconut source)
                if _coconut_case_match_check_2:  #119 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #119 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #119 (line in Coconut source)
                        if _coconut_match_temp_49:  #119 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'NodeF' only supports 1)")  #119 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #119 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #119 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_sentinel  #119 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_sentinel  #119 (line in Coconut source)
                        if not _coconut_match_temp_49:  #119 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut.getattr(NodeF, '__match_args__', ())  # type: _coconut.typing.Any  #119 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple):  #119 (line in Coconut source)
                                raise _coconut.TypeError("NodeF.__match_args__ must be a tuple")  #119 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_50) < 2:  #119 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'NodeF' only supports %s)" % (_coconut.len(_coconut_match_temp_50),))  #119 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_50[0], _coconut_sentinel)  #119 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_50[1], _coconut_sentinel)  #119 (line in Coconut source)
                            if (_coconut_match_temp_51 is not _coconut_sentinel) and (_coconut_match_temp_52 is not _coconut_sentinel):  #119 (line in Coconut source)
                                _coconut_match_set_name_label = _coconut_match_temp_51  #119 (line in Coconut source)
                                _coconut_match_set_name_children = _coconut_match_temp_52  #119 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #119 (line in Coconut source)
                        if _coconut_case_match_check_2:  #119 (line in Coconut source)
                            if _coconut_match_set_name_label is not _coconut_sentinel:  #119 (line in Coconut source)
                                label = _coconut_match_set_name_label  #119 (line in Coconut source)
                            if _coconut_match_set_name_children is not _coconut_sentinel:  #119 (line in Coconut source)
                                children = _coconut_match_set_name_children  #119 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #119 (line in Coconut source)
            return _coconut_tail_call(Node, label, list(children))  #120 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #121 (line in Coconut source)
        _coconut_case_match_check_2 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_2 and not (hasattr(layer, "__embed__")):  #121 (line in Coconut source)
            _coconut_case_match_check_2 = False  #121 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                assert hasattr(layer, "__embed__")  #121 (line in Coconut source)
            return _coconut_tail_call(layer.__embed__)  #122 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nil):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, Cons):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, Just):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, NodeF):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #110 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #110 (line in Coconut source)

    return _coconut_tail_call(Fix, layer)  #123 (line in Coconut source)


# The engine: unroll into a table, then fold it from the leaves up.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #103 (line in Coconut source)


class _Hole(_coconut.typing.NamedTuple("_Hole", [("index", 'int')])):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('index',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)



class _Done(_coconut.collections.namedtuple("_Done", ('value',))):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('value',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)



def _unroll(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any, expand: _coconut.typing.Callable[[T.Any], bool]=const(True)) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]):  #135 (line in Coconut source)
    """
    Unroll seed with coalg into (seeds, layers), where layers[i] is
    coalg(seeds[i]) with each child replaced by the _Hole of its index (or
    left alone if expand(child) is False); children always come after
    their parents.
    """  #143 (line in Coconut source)
    seeds: T.List[T.Any] = [seed,]  #144 (line in Coconut source)
    layers: T.List[T.Any] = []  #145 (line in Coconut source)

    @_coconut_tco  #147 (line in Coconut source)
    def hole(child: T.Any) -> T.Any:  #147 (line in Coconut source)
        if not expand(child):  #148 (line in Coconut source)
            return child  #149 (line in Coconut source)
        seeds.append(child)  # NOQA (building the table)  #150 (line in Coconut source)
        return _coconut_tail_call(_Hole, len(seeds) - 1)  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hole, None, {"T": lambda: T})  #147 (line in Coconut source)


    for s in seeds:  # seeds grows as the loop runs, so this visits every seed  #153 (line in Coconut source)
        layers.append(fmap(hole, coalg(s)))  # NOQA (building the table)  #154 (line in Coconut source)
    return (seeds, layers)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #135 (line in Coconut source)


def _fill(value: _coconut.typing.Callable[[int], T.Any], layer: T.Any) -> T.Any:  #158 (line in Coconut source)
    """Replace each _Hole child of layer with value(index), and unwrap finished (_Done) children."""  #159 (line in Coconut source)
    return fmap(lambda child: value(child.index) if (isinstance)(child, _Hole) else child.value if (isinstance)(child, _Done) else child, layer)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #158 (line in Coconut source)


def _fold_table(layers: T.List[T.Any], combine: _coconut.typing.Callable[[int, T.Any, _coconut.typing.Callable[[int], T.Any]], T.Any]) -> T.Any:  #168 (line in Coconut source)
    results: T.List[T.Any] = [None,] * len(layers)  #169 (line in Coconut source)
    for i in reversed(range(len(layers))):  #170 (line in Coconut source)
        results[i] = combine(i, layers[i], results.__getitem__)  # NOQA (filling in the table)  #171 (line in Coconut source)
    return results[0]  #172 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_table)  #168 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def hylo(alg: _coconut.typing.Callable[[T.Any], T.Any], coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    hylo :: Functor f => (f b -> b) -> (a -> f a) -> a -> b
    -- unfolds seed with coalg and folds the result with alg, without
    --  building the intermediate structure
    """  #183 (line in Coconut source)
    return _coconut_tail_call(_fold_table, _unroll(coalg, seed)[1], lambda i, layer, result: alg(_fill(result, layer)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hylo)  #178 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def cata(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #187 (line in Coconut source)
    """
    cata :: Recursive t => (Base t a -> a) -> t -> a
    -- folds t bottom-up: alg gets each layer with its children already folded
    """  #191 (line in Coconut source)
    if _is_sequence(t):  #192 (line in Coconut source)
        return reduce(lambda acc, x: alg(Cons(x, acc)), reversed(t), alg(Nil()))  #192 (line in Coconut source)
    return _coconut_tail_call(hylo, alg, project, t)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cata)  #187 (line in Coconut source)


fold = cata  #199 (line in Coconut source)


def para(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #202 (line in Coconut source)
    """
    para :: Recursive t => (Base t (t, a) -> a) -> t -> a
    -- like cata, but alg also sees each original child: its children are
    --  (subtree, folded result) pairs
    """  #207 (line in Coconut source)
    _coconut_where_seeds_0, _coconut_where_layers_0 = _unroll(project, t)  #209 (line in Coconut source)


    return _fold_table(_coconut_where_layers_0, lambda i, layer, result: alg(_fill(lambda j: (_coconut_where_seeds_0[j], result(j)), layer)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #202 (line in Coconut source)


class Cofree(_coconut.collections.namedtuple("Cofree", ('head', 'tail'))):  #212 (line in Coconut source)
    """
    data Cofree f a = a :< f (Cofree f a)
    -- a folded result, with the results for every layer below it
    """  #216 (line in Coconut source)


    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)

def histo(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #219 (line in Coconut source)
    """
    histo :: Recursive t => (Base t (Cofree (Base t) a) -> a) -> t -> a
    -- like cata, but alg sees the whole history of results below each
    --  layer, as Cofree values (head is a child's result, tail its layer)
    """  #224 (line in Coconut source)
    return _fold_table(_unroll(project, t)[1], lambda i, layer, result: _histo_step(alg, _fill(result, layer))).head  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histo)  #219 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _histo_step(alg: _coconut.typing.Callable[[T.Any], T.Any], filled: T.Any) -> Cofree:  #228 (line in Coconut source)
    return _coconut_tail_call(Cofree, alg(filled), filled)  #229 (line in Coconut source)


# Unfolds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_histo_step)  #228 (line in Coconut source)


def ana(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #235 (line in Coconut source)
    """
    ana :: Corecursive t => (a -> Base t a) -> a -> t
    -- unfolds seed top-down, building the structure with embed (ListF
    --  layers build a list, Maybe layers an int, other layers Fix values)
    """  #240 (line in Coconut source)
    _coconut_where_layers_1 = _unroll(coalg, seed)[1]  #246 (line in Coconut source)


    return (_ana_list(_coconut_where_layers_1) if all(((isinstance)(layer, (Nil, Cons)) for layer in _coconut_where_layers_1)) else _fold_table(_coconut_where_layers_1, lambda i, layer, result: embed(_fill(result, layer))))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ana)  #235 (line in Coconut source)


def _ana_list(layers: T.List[T.Any]) -> T.List[T.Any]:  #249 (line in Coconut source)
    return [layer.head for layer in layers if (isinstance)(layer, Cons)]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ana_list)  #249 (line in Coconut source)


unfold_ = ana  #253 (line in Coconut source)


def apo(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #256 (line in Coconut source)
    """
    apo :: Corecursive t => (a -> Base t (Either t a)) -> a -> t
    -- like ana, but coalg can end a branch early with Left(finished subtree)
    --  (and continue it with Right(seed))
    """  #261 (line in Coconut source)
    _coconut_where_layers_2 = _unroll(_coconut_base_compose(coalg, (_coconut_partial(fmap, _unwrap_apo), 0, False)), seed, lambda child: not ((isinstance)(child, _Done)))[1]  #263 (line in Coconut source)


    return _fold_table(_coconut_where_layers_2, lambda i, layer, result: embed(_fill(result, layer)))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apo)  #256 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _unwrap_apo(e: T.Any) -> T.Any:  #266 (line in Coconut source)
    if (isinstance)(e, Right):  #267 (line in Coconut source)
        return e.x  #267 (line in Coconut source)
    return _coconut_tail_call(_Done, e.x)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwrap_apo)  #266 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def refix(t: T.Any) -> T.Any:  #270 (line in Coconut source)
    """
    refix :: (Recursive s, Corecursive t, Base s ~ Base t) => s -> t
    -- converts between fixed points of the same base functor, e.g. a list
    --  to a Fix of ListF layers
    """  #275 (line in Coconut source)
    return _coconut_tail_call(cata, Fix, t)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refix)  #270 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    hoist :: (Recursive s, Corecursive t) => (forall a. Base s a -> Base t a) -> s -> t
    -- applies nat to every layer
    """  #283 (line in Coconut source)
    return _coconut_tail_call(cata, _coconut_base_compose(nat, (embed, 0, False)), t)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #279 (line in Coconut source)


__all__ = ["Fix", "unFix", "ListF", "Nil", "Cons", "NodeF", "TreeF", "project", "embed", "hylo", "cata", "fold", "para", "Cofree", "histo", "ana", "unfold_", "apo", "refix", "hoist"]  #287 (line in Coconut source)
