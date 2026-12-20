#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91199300

# Compiled with Coconut version 3.3.1-post_dev14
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
            case def __fmap__:
                case(Add(a, b), f) = Add(f(a), f(b))
                case(Mul(a, b), f) = Mul(f(a), f(b))
                case(Lit(n), _) = Lit(n)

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
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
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
    if TYPE_CHECKING:  #49 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ListF[_coconut.typing.Any]], ...]]'  #49 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ListF[_coconut.typing.Any]]]'  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_union_variants = ('Nil', 'Cons')  #49 (line in Coconut source)

    if TYPE_CHECKING:  #58 (line in Coconut source)
        @_coconut_tco  #58 (line in Coconut source)
        def __fmap__(self: ListF[_coconut_typevar_A_0], func: _coconut.typing.Callable[[T.Any], T.Any]) -> ListF:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #58 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: ListF[_coconut_typevar_A_0], func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
            if _coconut.isinstance(self, Cons):  #58 (line in Coconut source)
                pass  #58 (line in Coconut source)
            elif _coconut.isinstance(self, Nil):  #58 (line in Coconut source)
                pass  #58 (line in Coconut source)
            else:  #58 (line in Coconut source)
                _coconut.match_must_be_total(self)  #58 (line in Coconut source)

    else:  #58 (line in Coconut source)
        @_coconut_tco  #58 (line in Coconut source)
        @_coconut_mark_as_match  #59 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #58 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #58 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #60 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_temp_2 = False  # type: _coconut.bool  #60 (line in Coconut source)
                    func = _coconut_sentinel  #60 (line in Coconut source)
                    h = _coconut_sentinel  #60 (line in Coconut source)
                    t = _coconut_sentinel  #60 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                    _coconut_match_temp_4 = Cons  #60 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3  #60 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_4)):  #60 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_4, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_4)  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    _coconut_match_check_0 = False  #60 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #60 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #60 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #60 (line in Coconut source)
                        if _coconut_match_temp_1:  #60 (line in Coconut source)
                            if TYPE_CHECKING:  #60 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_temp_0  #60 (line in Coconut source)
                            else:  #60 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #60 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) >= 2:  #60 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_5[0]  #60 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_5[1]  #60 (line in Coconut source)
                                _coconut_match_temp_6 = (_coconut.len(_coconut_match_temp_5) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_5) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_5[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_5) == 2  #60 (line in Coconut source)
                                if _coconut_match_temp_6:  #60 (line in Coconut source)
                                    _coconut_match_check_0 = True  #60 (line in Coconut source)
                        if _coconut_match_check_0:  #60 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #60 (line in Coconut source)
                                h = _coconut_match_set_name_h  #60 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #60 (line in Coconut source)
                                t = _coconut_match_set_name_t  #60 (line in Coconut source)

                    if not _coconut_match_check_0:  #60 (line in Coconut source)
                        if not _coconut_match_temp_1:  #60 (line in Coconut source)
                            if TYPE_CHECKING:  #60 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_0, Cons)  #60 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(Cons, _coconut_match_temp_0)  #60 (line in Coconut source)
                            else:  #60 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(Cons, _coconut_match_temp_0)  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                        if _coconut_match_check_0:  #60 (line in Coconut source)
                            _coconut_match_check_0 = False  #60 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #60 (line in Coconut source)
                                if _coconut_match_temp_2:  #60 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports 1)")  #60 (line in Coconut source)
                                    _coconut_match_check_0 = True  #60 (line in Coconut source)

                            if not _coconut_match_check_0:  #60 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_sentinel  #60 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_sentinel  #60 (line in Coconut source)
                                if not _coconut_match_temp_2:  #60 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut.getattr(Cons, '__match_args__', ())  # type: _coconut.typing.Any  #60 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_7) is not _coconut.tuple:  #60 (line in Coconut source)
                                        raise _coconut.TypeError("Cons.__match_args__ must be a tuple")  #60 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_7) < 2:  #60 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #60 (line in Coconut source)
                                    _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_7[0], _coconut_sentinel)  #60 (line in Coconut source)
                                    _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_7[1], _coconut_sentinel)  #60 (line in Coconut source)
                                    if (_coconut_match_temp_8 is not _coconut_sentinel) and (_coconut_match_temp_9 is not _coconut_sentinel):  #60 (line in Coconut source)
                                        _coconut_match_set_name_h = _coconut_match_temp_8  #60 (line in Coconut source)
                                        _coconut_match_set_name_t = _coconut_match_temp_9  #60 (line in Coconut source)
                                        _coconut_match_check_0 = True  #60 (line in Coconut source)
                                if _coconut_match_check_0:  #60 (line in Coconut source)
                                    if _coconut_match_set_name_h is not _coconut_sentinel:  #60 (line in Coconut source)
                                        h = _coconut_match_set_name_h  #60 (line in Coconut source)
                                    if _coconut_match_set_name_t is not _coconut_sentinel:  #60 (line in Coconut source)
                                        t = _coconut_match_set_name_t  #60 (line in Coconut source)




                if _coconut_match_check_0:  #60 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #60 (line in Coconut source)
                        func = _coconut_match_set_name_func  #60 (line in Coconut source)

                if _coconut_match_check_0:  #60 (line in Coconut source)

                        return _coconut_tail_call_of(Cons)(h, func(t))  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Nil)):  #61 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                    if TYPE_CHECKING:  #61 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_sentinel  #61 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_sentinel  #61 (line in Coconut source)
                        _coconut_match_temp_12 = False  # type: _coconut.bool  #61 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #61 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #61 (line in Coconut source)
                        _coconut_match_temp_13 = Nil  #61 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, _coconut_match_temp_13)):  #61 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut.getattr(_coconut_match_temp_13, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_13)  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                    if _coconut_match_check_0:  #61 (line in Coconut source)
                        _coconut_match_check_0 = False  #61 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #61 (line in Coconut source)
                            if _coconut_match_temp_11:  #61 (line in Coconut source)
                                _coconut_match_temp_14 = (_coconut_tuple_len(_coconut_match_temp_10) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_10, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_10, i) == _coconut.getattr(_coconut_match_temp_10, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_10, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_10, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_10) == 0  #61 (line in Coconut source)
                                if _coconut_match_temp_14:  #61 (line in Coconut source)
                                    _coconut_match_check_0 = True  #61 (line in Coconut source)

                        if not _coconut_match_check_0:  #61 (line in Coconut source)
                            if not _coconut_match_temp_11:  #61 (line in Coconut source)
                                if TYPE_CHECKING:  #61 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_10, Nil)  #61 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut_self_match(Nil, _coconut_match_temp_10)  #61 (line in Coconut source)
                                else:  #61 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut_self_match(Nil, _coconut_match_temp_10)  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                            if _coconut_match_check_0:  #61 (line in Coconut source)
                                _coconut_match_check_0 = False  #61 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #61 (line in Coconut source)
                                    if _coconut_match_temp_12:  #61 (line in Coconut source)
                                        _coconut_match_check_0 = True  #61 (line in Coconut source)

                                if not _coconut_match_check_0:  #61 (line in Coconut source)
                                    if not _coconut_match_temp_12:  #61 (line in Coconut source)
                                        _coconut_match_check_0 = True  #61 (line in Coconut source)





                if _coconut_match_check_0:  #61 (line in Coconut source)

                        return _coconut_tail_call_of(Nil)()  #61 (line in Coconut source)



            if _coconut_match_check_0 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args)  #58 (line in Coconut source)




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
    _coconut_union_ListF.__union_variants__ = (Nil, Cons)  #49 (line in Coconut source)
    _coconut_union_ListF.__union__ = _coconut_union_ListF  #49 (line in Coconut source)
    ListF = _coconut_union_ListF  #49 (line in Coconut source)

class NodeF(_coconut.typing.NamedTuple("NodeF", [("rootLabel", '_coconut.typing.Any'), ("subForest", '_coconut.typing.Sequence[T.Any]')])):  #64 (line in Coconut source)
    """
    data TreeF a b = NodeF {rootLabel :: a, subForest :: [b]}
    -- the base functor of Data.Tree's rose trees
    """  #68 (line in Coconut source)

    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('rootLabel', 'subForest')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootLabel, subForest,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    @_coconut_tco  #70 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> NodeF:  #70 (line in Coconut source)
        return _coconut_tail_call_of(NodeF)(self.rootLabel, tuple((func(t) for t in self.subForest)))  #71 (line in Coconut source)



TreeF = NodeF  #74 (line in Coconut source)


def _is_sequence(t: T.Any) -> bool:  #77 (line in Coconut source)
    """Whether t is a Haskell list: a list, str, or plain tuple (not a data type)."""  #78 (line in Coconut source)
    return (isinstance)(t, (list, str)) or _is_plain_tuple(t)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_sequence)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def project(t: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    project :: Recursive t => t -> Base t t
    -- unrolls one layer: Fix(layer) to layer, a list (or str or tuple) to
    --  ListF, an int n >= 0 to Maybe (Nothing for 0, Just(n - 1) otherwise),
    --  a Data.Tree Node to NodeF, or anything with a __project__ method
    """  #88 (line in Coconut source)
    _coconut_case_match_to_0 = t  #89 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #90 (line in Coconut source)
        layer = _coconut_sentinel  #90 (line in Coconut source)
    _coconut_match_temp_15 = Fix  #90 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_15)):  #90 (line in Coconut source)
        _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #90 (line in Coconut source)
        _coconut_case_match_check_0 = True  #90 (line in Coconut source)
    if _coconut_case_match_check_0:  #90 (line in Coconut source)
        _coconut_case_match_check_0 = False  #90 (line in Coconut source)
        if not _coconut_case_match_check_0:  #90 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_temp_16:  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Fix)  #90 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_case_match_to_0  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #90 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_17) >= 1:  #90 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_match_temp_17[0]  #90 (line in Coconut source)
                    _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #90 (line in Coconut source)
                    if _coconut_match_temp_18:  #90 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_case_match_check_0:  #90 (line in Coconut source)
                if _coconut_match_set_name_layer is not _coconut_sentinel:  #90 (line in Coconut source)
                    layer = _coconut_match_set_name_layer  #90 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #90 (line in Coconut source)
            if not _coconut_match_temp_16:  #90 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_self_match(Fix, _coconut_case_match_to_0)  #90 (line in Coconut source)
                _coconut_case_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_case_match_check_0:  #90 (line in Coconut source)
                _coconut_case_match_check_0 = False  #90 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_sentinel  #90 (line in Coconut source)
                    if _coconut_match_temp_19:  #90 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_case_match_to_0  #90 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #90 (line in Coconut source)
                    if _coconut_case_match_check_0:  #90 (line in Coconut source)
                        if _coconut_match_set_name_layer is not _coconut_sentinel:  #90 (line in Coconut source)
                            layer = _coconut_match_set_name_layer  #90 (line in Coconut source)

                if not _coconut_case_match_check_0:  #90 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_sentinel  #90 (line in Coconut source)
                    if not _coconut_match_temp_19:  #90 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.getattr(Fix, '__match_args__', ())  # type: _coconut.typing.Any  #90 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_20) is not _coconut.tuple:  #90 (line in Coconut source)
                            raise _coconut.TypeError("Fix.__match_args__ must be a tuple")  #90 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_20) < 1:  #90 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Fix' only supports %s)" % (_coconut.len(_coconut_match_temp_20),))  #90 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_20[0], _coconut_sentinel)  #90 (line in Coconut source)
                        if _coconut_match_temp_21 is not _coconut_sentinel:  #90 (line in Coconut source)
                            _coconut_match_set_name_layer = _coconut_match_temp_21  #90 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #90 (line in Coconut source)
                    if _coconut_case_match_check_0:  #90 (line in Coconut source)
                        if _coconut_match_set_name_layer is not _coconut_sentinel:  #90 (line in Coconut source)
                            layer = _coconut_match_set_name_layer  #90 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
        return layer  #91 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #92 (line in Coconut source)
        _coconut_case_match_check_0 = True  #92 (line in Coconut source)
        if _coconut_case_match_check_0 and not (hasattr(t, "__project__")):  #92 (line in Coconut source)
            _coconut_case_match_check_0 = False  #92 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                assert hasattr(t, "__project__")  #92 (line in Coconut source)
            return _coconut_tail_call_of(t.__project__)()  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #94 (line in Coconut source)
        _coconut_case_match_check_0 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_is_sequence(t)):  #94 (line in Coconut source)
            _coconut_case_match_check_0 = False  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                assert _is_sequence(t)  #94 (line in Coconut source)
            if t:  #95 (line in Coconut source)
                return _coconut_tail_call_of(Cons)(t[0], t[1:])  #95 (line in Coconut source)
            return _coconut_tail_call_of(Nil)()  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
            _coconut_match_temp_22 = False  # type: _coconut.bool  #96 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, int):  #96 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_self_match(int, _coconut_case_match_to_0)  #96 (line in Coconut source)
            _coconut_case_match_check_0 = True  #96 (line in Coconut source)
        if _coconut_case_match_check_0:  #96 (line in Coconut source)
            _coconut_case_match_check_0 = False  #96 (line in Coconut source)
            if not _coconut_case_match_check_0:  #96 (line in Coconut source)
                if _coconut_match_temp_22:  #96 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #96 (line in Coconut source)

            if not _coconut_case_match_check_0:  #96 (line in Coconut source)
                if not _coconut_match_temp_22:  #96 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #96 (line in Coconut source)


        if _coconut_case_match_check_0 and not (t >= 0):  #96 (line in Coconut source)
            _coconut_case_match_check_0 = False  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                assert t >= 0  #96 (line in Coconut source)
            if t:  #97 (line in Coconut source)
                return _coconut_tail_call_of(Just)(t - 1)  #97 (line in Coconut source)
            return nothing  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
            _coconut_match_temp_23 = False  # type: _coconut.bool  #98 (line in Coconut source)
            label = _coconut_sentinel  #98 (line in Coconut source)
            children = _coconut_sentinel  #98 (line in Coconut source)
        _coconut_match_temp_24 = Node  #98 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_24)):  #98 (line in Coconut source)
            _coconut_match_temp_25 = _coconut.getattr(_coconut_match_temp_24, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_24)  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_0:  #98 (line in Coconut source)
            _coconut_case_match_check_0 = False  #98 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #98 (line in Coconut source)
                if _coconut_match_temp_25:  #98 (line in Coconut source)
                    if TYPE_CHECKING:  #98 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_case_match_to_0  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #98 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_26) >= 2:  #98 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_26[0]  #98 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_26[1]  #98 (line in Coconut source)
                        _coconut_match_temp_27 = (_coconut.len(_coconut_match_temp_26) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_26) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_26[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_26) == 2  #98 (line in Coconut source)
                        if _coconut_match_temp_27:  #98 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_case_match_check_0:  #98 (line in Coconut source)
                    if _coconut_match_set_name_label is not _coconut_sentinel:  #98 (line in Coconut source)
                        label = _coconut_match_set_name_label  #98 (line in Coconut source)
                    if _coconut_match_set_name_children is not _coconut_sentinel:  #98 (line in Coconut source)
                        children = _coconut_match_set_name_children  #98 (line in Coconut source)

            if not _coconut_case_match_check_0:  #98 (line in Coconut source)
                if not _coconut_match_temp_25:  #98 (line in Coconut source)
                    if TYPE_CHECKING:  #98 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Node)  #98 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_self_match(Node, _coconut_case_match_to_0)  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_self_match(Node, _coconut_case_match_to_0)  #98 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_case_match_check_0:  #98 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #98 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #98 (line in Coconut source)
                        if _coconut_match_temp_23:  #98 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Node' only supports 1)")  #98 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #98 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #98 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_sentinel  #98 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_sentinel  #98 (line in Coconut source)
                        if not _coconut_match_temp_23:  #98 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.getattr(Node, '__match_args__', ())  # type: _coconut.typing.Any  #98 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_28) is not _coconut.tuple:  #98 (line in Coconut source)
                                raise _coconut.TypeError("Node.__match_args__ must be a tuple")  #98 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_28) < 2:  #98 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Node' only supports %s)" % (_coconut.len(_coconut_match_temp_28),))  #98 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_28[0], _coconut_sentinel)  #98 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_28[1], _coconut_sentinel)  #98 (line in Coconut source)
                            if (_coconut_match_temp_29 is not _coconut_sentinel) and (_coconut_match_temp_30 is not _coconut_sentinel):  #98 (line in Coconut source)
                                _coconut_match_set_name_label = _coconut_match_temp_29  #98 (line in Coconut source)
                                _coconut_match_set_name_children = _coconut_match_temp_30  #98 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #98 (line in Coconut source)
                        if _coconut_case_match_check_0:  #98 (line in Coconut source)
                            if _coconut_match_set_name_label is not _coconut_sentinel:  #98 (line in Coconut source)
                                label = _coconut_match_set_name_label  #98 (line in Coconut source)
                            if _coconut_match_set_name_children is not _coconut_sentinel:  #98 (line in Coconut source)
                                children = _coconut_match_set_name_children  #98 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
            return _coconut_tail_call_of(NodeF)(label, tuple(children))  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        raise TypeError("no base functor for " + repr(t))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(project)  #82 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def embed(layer: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    embed :: Corecursive t => Base t t -> t
    -- rolls one layer back up: ListF to a list, Maybe to an int, NodeF to
    --  a Data.Tree Node, anything with an __embed__ method by that method,
    --  and any other layer to Fix(layer)
    """  #110 (line in Coconut source)
    _coconut_case_match_to_1 = layer  #111 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #112 (line in Coconut source)
    _coconut_match_temp_31 = Nil  #112 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_31)):  #112 (line in Coconut source)
        _coconut_match_temp_32 = _coconut.getattr(_coconut_match_temp_31, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_31)  #112 (line in Coconut source)
        _coconut_case_match_check_1 = True  #112 (line in Coconut source)
    if _coconut_case_match_check_1:  #112 (line in Coconut source)
        _coconut_case_match_check_1 = False  #112 (line in Coconut source)
        if not _coconut_case_match_check_1:  #112 (line in Coconut source)
            if _coconut_match_temp_32:  #112 (line in Coconut source)
                if TYPE_CHECKING:  #112 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_1, Nil)  #112 (line in Coconut source)
                _coconut_match_temp_33 = (_coconut_tuple_len(_coconut_case_match_to_1) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_1) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_1, i) == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_1) == 0  #112 (line in Coconut source)
                if _coconut_match_temp_33:  #112 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #112 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #112 (line in Coconut source)
            if not _coconut_match_temp_32:  #112 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_self_match(Nil, _coconut_case_match_to_1)  #112 (line in Coconut source)
                _coconut_case_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_1:  #112 (line in Coconut source)
                _coconut_case_match_check_1 = False  #112 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #112 (line in Coconut source)
                    if _coconut_match_temp_34:  #112 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #112 (line in Coconut source)

                if not _coconut_case_match_check_1:  #112 (line in Coconut source)
                    if not _coconut_match_temp_34:  #112 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #112 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #112 (line in Coconut source)
        return []  #113 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #114 (line in Coconut source)
            h = _coconut_sentinel  #114 (line in Coconut source)
            t = _coconut_sentinel  #114 (line in Coconut source)
        _coconut_match_temp_35 = Cons  #114 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_35)):  #114 (line in Coconut source)
            _coconut_match_temp_36 = _coconut.getattr(_coconut_match_temp_35, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_35)  #114 (line in Coconut source)
            _coconut_case_match_check_1 = True  #114 (line in Coconut source)
        if _coconut_case_match_check_1:  #114 (line in Coconut source)
            _coconut_case_match_check_1 = False  #114 (line in Coconut source)
            if not _coconut_case_match_check_1:  #114 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_temp_36:  #114 (line in Coconut source)
                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, Cons)  #114 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_case_match_to_1  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #114 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_37) >= 2:  #114 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_37[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_37[1]  #114 (line in Coconut source)
                        _coconut_match_temp_38 = (_coconut.len(_coconut_match_temp_37) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_37) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_37[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_37) == 2  #114 (line in Coconut source)
                        if _coconut_match_temp_38:  #114 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #114 (line in Coconut source)
                if _coconut_case_match_check_1:  #114 (line in Coconut source)
                    if _coconut_match_set_name_h is not _coconut_sentinel:  #114 (line in Coconut source)
                        h = _coconut_match_set_name_h  #114 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #114 (line in Coconut source)
                        t = _coconut_match_set_name_t  #114 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #114 (line in Coconut source)
                if not _coconut_match_temp_36:  #114 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_self_match(Cons, _coconut_case_match_to_1)  #114 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #114 (line in Coconut source)
                if _coconut_case_match_check_1:  #114 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #114 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #114 (line in Coconut source)
                        if _coconut_match_temp_39:  #114 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports 1)")  #114 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #114 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #114 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_sentinel  #114 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #114 (line in Coconut source)
                        if not _coconut_match_temp_39:  #114 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut.getattr(Cons, '__match_args__', ())  # type: _coconut.typing.Any  #114 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_40) is not _coconut.tuple:  #114 (line in Coconut source)
                                raise _coconut.TypeError("Cons.__match_args__ must be a tuple")  #114 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_40) < 2:  #114 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Cons' only supports %s)" % (_coconut.len(_coconut_match_temp_40),))  #114 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_40[0], _coconut_sentinel)  #114 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_40[1], _coconut_sentinel)  #114 (line in Coconut source)
                            if (_coconut_match_temp_41 is not _coconut_sentinel) and (_coconut_match_temp_42 is not _coconut_sentinel):  #114 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_41  #114 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_42  #114 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #114 (line in Coconut source)
                        if _coconut_case_match_check_1:  #114 (line in Coconut source)
                            if _coconut_match_set_name_h is not _coconut_sentinel:  #114 (line in Coconut source)
                                h = _coconut_match_set_name_h  #114 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #114 (line in Coconut source)
                                t = _coconut_match_set_name_t  #114 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #114 (line in Coconut source)
            return [h,] + list(t)  #115 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #116 (line in Coconut source)
            _coconut_match_temp_43 = False  # type: _coconut.bool  #116 (line in Coconut source)
            n = _coconut_sentinel  #116 (line in Coconut source)
        _coconut_match_temp_44 = Just  #116 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_44)):  #116 (line in Coconut source)
            _coconut_match_temp_45 = _coconut.getattr(_coconut_match_temp_44, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_44)  #116 (line in Coconut source)
            _coconut_case_match_check_1 = True  #116 (line in Coconut source)
        if _coconut_case_match_check_1:  #116 (line in Coconut source)
            _coconut_case_match_check_1 = False  #116 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_temp_45:  #116 (line in Coconut source)
                    if TYPE_CHECKING:  #116 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_case_match_to_1  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #116 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_46) >= 1:  #116 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_46[0]  #116 (line in Coconut source)
                        _coconut_match_temp_47 = (_coconut.len(_coconut_match_temp_46) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_46) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_46[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_46) == 1  #116 (line in Coconut source)
                        if _coconut_match_temp_47:  #116 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_case_match_check_1:  #116 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #116 (line in Coconut source)
                        n = _coconut_match_set_name_n  #116 (line in Coconut source)

            if not _coconut_case_match_check_1:  #116 (line in Coconut source)
                if not _coconut_match_temp_45:  #116 (line in Coconut source)
                    if TYPE_CHECKING:  #116 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, Just)  #116 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_self_match(Just, _coconut_case_match_to_1)  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_self_match(Just, _coconut_case_match_to_1)  #116 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_case_match_check_1:  #116 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #116 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #116 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #116 (line in Coconut source)
                        if _coconut_match_temp_43:  #116 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_1  #116 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #116 (line in Coconut source)
                        if _coconut_case_match_check_1:  #116 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #116 (line in Coconut source)
                                n = _coconut_match_set_name_n  #116 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #116 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #116 (line in Coconut source)
                        if not _coconut_match_temp_43:  #116 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #116 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_48) is not _coconut.tuple:  #116 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #116 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_48) < 1:  #116 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #116 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_48[0], _coconut_sentinel)  #116 (line in Coconut source)
                            if _coconut_match_temp_49 is not _coconut_sentinel:  #116 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_49  #116 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #116 (line in Coconut source)
                        if _coconut_case_match_check_1:  #116 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #116 (line in Coconut source)
                                n = _coconut_match_set_name_n  #116 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #116 (line in Coconut source)
            return n + 1  #117 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #118 (line in Coconut source)
        _coconut_case_match_check_1 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_1 and not (layer == nothing):  #118 (line in Coconut source)
            _coconut_case_match_check_1 = False  #118 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                assert layer == nothing  #118 (line in Coconut source)
            return 0  #119 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #120 (line in Coconut source)
            label = _coconut_sentinel  #120 (line in Coconut source)
            children = _coconut_sentinel  #120 (line in Coconut source)
        _coconut_match_temp_50 = NodeF  #120 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_50)):  #120 (line in Coconut source)
            _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_50, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_50)  #120 (line in Coconut source)
            _coconut_case_match_check_1 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_1:  #120 (line in Coconut source)
            _coconut_case_match_check_1 = False  #120 (line in Coconut source)
            if not _coconut_case_match_check_1:  #120 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_sentinel  #120 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_sentinel  #120 (line in Coconut source)
                if _coconut_match_temp_51:  #120 (line in Coconut source)
                    if TYPE_CHECKING:  #120 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, NodeF)  #120 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_case_match_to_1  #120 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #120 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_52) >= 2:  #120 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_52[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_52[1]  #120 (line in Coconut source)
                        _coconut_match_temp_53 = (_coconut.len(_coconut_match_temp_52) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_52) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_52[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_52) == 2  #120 (line in Coconut source)
                        if _coconut_match_temp_53:  #120 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #120 (line in Coconut source)
                if _coconut_case_match_check_1:  #120 (line in Coconut source)
                    if _coconut_match_set_name_label is not _coconut_sentinel:  #120 (line in Coconut source)
                        label = _coconut_match_set_name_label  #120 (line in Coconut source)
                    if _coconut_match_set_name_children is not _coconut_sentinel:  #120 (line in Coconut source)
                        children = _coconut_match_set_name_children  #120 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #120 (line in Coconut source)
                if not _coconut_match_temp_51:  #120 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_self_match(NodeF, _coconut_case_match_to_1)  #120 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #120 (line in Coconut source)
                if _coconut_case_match_check_1:  #120 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #120 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #120 (line in Coconut source)
                        if _coconut_match_temp_54:  #120 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'NodeF' only supports 1)")  #120 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #120 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #120 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_sentinel  #120 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_sentinel  #120 (line in Coconut source)
                        if not _coconut_match_temp_54:  #120 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut.getattr(NodeF, '__match_args__', ())  # type: _coconut.typing.Any  #120 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_55) is not _coconut.tuple:  #120 (line in Coconut source)
                                raise _coconut.TypeError("NodeF.__match_args__ must be a tuple")  #120 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_55) < 2:  #120 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'NodeF' only supports %s)" % (_coconut.len(_coconut_match_temp_55),))  #120 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_55[0], _coconut_sentinel)  #120 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_55[1], _coconut_sentinel)  #120 (line in Coconut source)
                            if (_coconut_match_temp_56 is not _coconut_sentinel) and (_coconut_match_temp_57 is not _coconut_sentinel):  #120 (line in Coconut source)
                                _coconut_match_set_name_label = _coconut_match_temp_56  #120 (line in Coconut source)
                                _coconut_match_set_name_children = _coconut_match_temp_57  #120 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #120 (line in Coconut source)
                        if _coconut_case_match_check_1:  #120 (line in Coconut source)
                            if _coconut_match_set_name_label is not _coconut_sentinel:  #120 (line in Coconut source)
                                label = _coconut_match_set_name_label  #120 (line in Coconut source)
                            if _coconut_match_set_name_children is not _coconut_sentinel:  #120 (line in Coconut source)
                                children = _coconut_match_set_name_children  #120 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #120 (line in Coconut source)
            return _coconut_tail_call_of(Node)(label, list(children))  #121 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #122 (line in Coconut source)
        _coconut_case_match_check_1 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_1 and not (hasattr(layer, "__embed__")):  #122 (line in Coconut source)
            _coconut_case_match_check_1 = False  #122 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                assert hasattr(layer, "__embed__")  #122 (line in Coconut source)
            return _coconut_tail_call_of(layer.__embed__)()  #123 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #111 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nil):  #111 (line in Coconut source)
                _coconut.match_already_handled()  #111 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, Cons):  #111 (line in Coconut source)
                _coconut.match_already_handled()  #111 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, Just):  #111 (line in Coconut source)
                _coconut.match_already_handled()  #111 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, NodeF):  #111 (line in Coconut source)
                _coconut.match_already_handled()  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #111 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #111 (line in Coconut source)

    return _coconut_tail_call_of(Fix)(layer)  #124 (line in Coconut source)


# The engine: unroll into a table, then fold it from the leaves up.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #104 (line in Coconut source)


class _Hole(_coconut.typing.NamedTuple("_Hole", [("index", 'int')])):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('index',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)



class _Done(_coconut.collections.namedtuple("_Done", ('value',))):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('value',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)



def _unroll(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any, expand: _coconut.typing.Callable[[T.Any], bool]=const(True)) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]):  #136 (line in Coconut source)
    """
    Unroll seed with coalg into (seeds, layers), where layers[i] is
    coalg(seeds[i]) with each child replaced by the _Hole of its index (or
    left alone if expand(child) is False); children always come after
    their parents.
    """  #144 (line in Coconut source)
    seeds: T.List[T.Any] = [seed,]  #145 (line in Coconut source)

    @_coconut_tco  #147 (line in Coconut source)
    def hole(child: T.Any) -> T.Any:  #147 (line in Coconut source)
        if not expand(child):  #148 (line in Coconut source)
            return child  #149 (line in Coconut source)
        seeds.append(child)  # NOQA (building the table)  #150 (line in Coconut source)
        return _coconut_tail_call_of(_Hole)(len(seeds) - 1)  #151 (line in Coconut source)

# seeds grows as this runs, so it visits every seed
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hole, None, {"T": lambda: T})  #147 (line in Coconut source)


    layers = [fmap(hole, coalg(s)) for s in seeds]  #154 (line in Coconut source)
    return (seeds, layers)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unroll)  #136 (line in Coconut source)


def _fill(value: _coconut.typing.Callable[[int], T.Any], layer: T.Any) -> T.Any:  #158 (line in Coconut source)
    """Replace each _Hole child of layer with value(index), and unwrap finished (_Done) children."""  #159 (line in Coconut source)
    return fmap(lambda child: value(child.index) if (isinstance)(child, _Hole) else child.value if (isinstance)(child, _Done) else child, layer)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #158 (line in Coconut source)


def _fold_table(layers: T.List[T.Any], combine: _coconut.typing.Callable[[int, T.Any, _coconut.typing.Callable[[int], T.Any]], T.Any]) -> T.Any:  #168 (line in Coconut source)
    results: T.List[T.Any] = [None,] * len(layers)  #169 (line in Coconut source)

    def fill(i: int) -> None:  #171 (line in Coconut source)
        results[i] = combine(i, layers[i], results.__getitem__)  # NOQA (filling in the table)  #172 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill, None, {"int": lambda: int})  #171 (line in Coconut source)


    ((consume)((map)(fill, reversed(range(len(layers))))))  #174 (line in Coconut source)
    return results[0]  #179 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_table)  #168 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def hylo(alg: _coconut.typing.Callable[[T.Any], T.Any], coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #185 (line in Coconut source)
    """
    hylo :: Functor f => (f b -> b) -> (a -> f a) -> a -> b
    -- unfolds seed with coalg and folds the result with alg, without
    --  building the intermediate structure
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_fold_table)(_unroll(coalg, seed)[1], lambda i, layer, result: alg(_fill(result, layer)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hylo)  #185 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def cata(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #194 (line in Coconut source)
    """
    cata :: Recursive t => (Base t a -> a) -> t -> a
    -- folds t bottom-up: alg gets each layer with its children already folded
    """  #198 (line in Coconut source)
    if _is_sequence(t):  #199 (line in Coconut source)
        return reduce(lambda acc, x: alg(Cons(x, acc)), reversed(t), alg(Nil()))  #199 (line in Coconut source)
    return _coconut_tail_call_of(hylo)(alg, project, t)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cata)  #194 (line in Coconut source)


fold = cata  #206 (line in Coconut source)


def para(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #209 (line in Coconut source)
    """
    para :: Recursive t => (Base t (t, a) -> a) -> t -> a
    -- like cata, but alg also sees each original child: its children are
    --  (subtree, folded result) pairs
    """  #214 (line in Coconut source)
    _coconut_where_seeds_0, _coconut_where_layers_0 = _unroll(project, t)  #216 (line in Coconut source)


    return _fold_table(_coconut_where_layers_0, lambda i, layer, result: alg(_fill(lambda j: (_coconut_where_seeds_0[j], result(j)), layer)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #209 (line in Coconut source)


class Cofree(_coconut.collections.namedtuple("Cofree", ('head', 'tail'))):  #219 (line in Coconut source)
    """
    data Cofree f a = a :< f (Cofree f a)
    -- a folded result, with the results for every layer below it
    """  #223 (line in Coconut source)


    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)

def histo(alg: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #226 (line in Coconut source)
    """
    histo :: Recursive t => (Base t (Cofree (Base t) a) -> a) -> t -> a
    -- like cata, but alg sees the whole history of results below each
    --  layer, as Cofree values (head is a child's result, tail its layer)
    """  #231 (line in Coconut source)
    return _fold_table(_unroll(project, t)[1], lambda i, layer, result: _histo_step(alg, _fill(result, layer))).head  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histo)  #226 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _histo_step(alg: _coconut.typing.Callable[[T.Any], T.Any], filled: T.Any) -> Cofree:  #235 (line in Coconut source)
    return _coconut_tail_call_of(Cofree)(alg(filled), filled)  #236 (line in Coconut source)


# Unfolds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_histo_step)  #235 (line in Coconut source)


def ana(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #242 (line in Coconut source)
    """
    ana :: Corecursive t => (a -> Base t a) -> a -> t
    -- unfolds seed top-down, building the structure with embed (ListF
    --  layers build a list, Maybe layers an int, other layers Fix values)
    """  #247 (line in Coconut source)
    _coconut_where_layers_1 = _unroll(coalg, seed)[1]  #253 (line in Coconut source)


    return (_ana_list(_coconut_where_layers_1) if all(((isinstance)(layer, (Nil, Cons)) for layer in _coconut_where_layers_1)) else _fold_table(_coconut_where_layers_1, lambda i, layer, result: embed(_fill(result, layer))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ana)  #242 (line in Coconut source)


def _ana_list(layers: T.List[T.Any]) -> T.List[T.Any]:  #256 (line in Coconut source)
    return [layer.head for layer in layers if (isinstance)(layer, Cons)]  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ana_list)  #256 (line in Coconut source)


unfold_ = ana  #260 (line in Coconut source)


def apo(coalg: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> T.Any:  #263 (line in Coconut source)
    """
    apo :: Corecursive t => (a -> Base t (Either t a)) -> a -> t
    -- like ana, but coalg can end a branch early with Left(finished subtree)
    --  (and continue it with Right(seed))
    """  #268 (line in Coconut source)
    _coconut_where_layers_2 = _unroll(_coconut_base_compose(coalg, (_coconut_partial(fmap, _unwrap_apo), 0, False)), seed, lambda child: not ((isinstance)(child, _Done)))[1]  #270 (line in Coconut source)


    return _fold_table(_coconut_where_layers_2, lambda i, layer, result: embed(_fill(result, layer)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apo)  #263 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _unwrap_apo(e: T.Any) -> T.Any:  #273 (line in Coconut source)
    if (isinstance)(e, Right):  #274 (line in Coconut source)
        return e.x  #274 (line in Coconut source)
    return _coconut_tail_call_of(_Done)(e.x)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unwrap_apo)  #273 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def refix(t: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    refix :: (Recursive s, Corecursive t, Base s ~ Base t) => s -> t
    -- converts between fixed points of the same base functor, e.g. a list
    --  to a Fix of ListF layers
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(cata)(Fix, t)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refix)  #277 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def hoist(nat: _coconut.typing.Callable[[T.Any], T.Any], t: T.Any) -> T.Any:  #286 (line in Coconut source)
    """
    hoist :: (Recursive s, Corecursive t) => (forall a. Base s a -> Base t a) -> s -> t
    -- applies nat to every layer
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(cata)(_coconut_base_compose(nat, (embed, 0, False)), t)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #286 (line in Coconut source)


__all__ = ["Fix", "unFix", "ListF", "Nil", "Cons", "NodeF", "TreeF", "project", "embed", "hylo", "cata", "fold", "para", "Cofree", "histo", "ana", "unfold_", "apo", "refix", "hoist"]  #294 (line in Coconut source)
