#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d99bfea

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/base/types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's basic data types (Bool, Maybe, Either, Ordering, tuples),
the Eq and Ord type classes, and basic combinators.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import bot  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.util import deriving  #15 (line in Coconut source)


#: Haskell's (), whose only value is ()
if TYPE_CHECKING:  #19 (line in Coconut source)
    Unit: _coconut.typing.TypeAlias = 'T.Tuple[()]'  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Unit = _coconut_type_alias('Unit', 'T.Tuple[()]', _coconut.globals())  #19 (line in Coconut source)



# Bool:

Bool = bool  #24 (line in Coconut source)


def not_(x: bool) -> bool:  #27 (line in Coconut source)
    """
    not_ :: Bool -> Bool
    not_ = not
    """  #31 (line in Coconut source)
    return not x  #32 (line in Coconut source)


#: otherwise :: Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #27 (line in Coconut source)


otherwise: bool = True  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


# Eq and Ord:


class Eq(T.Protocol):  #42 (line in Coconut source)
    """
    class Eq a where
        (==), (/=) :: a -> a -> Bool
    -- Eq is just Python's __eq__ and __ne__
    """  #47 (line in Coconut source)
    def __eq__(self, other: T.Any, /) -> bool:  #48 (line in Coconut source)
        return bot  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)

class Ord(Eq, T.Protocol):  #51 (line in Coconut source)
    """
    class Eq a => Ord a where
        compare :: a -> a -> Ordering
        (<), (<=), (>), (>=) :: a -> a -> Bool
        max, min :: a -> a -> a
    -- Ord is just Python's __lt__, __le__, __gt__, and __ge__
    """  #58 (line in Coconut source)
    def __lt__(self, other: T.Any, /) -> bool:  #59 (line in Coconut source)
        return bot  #59 (line in Coconut source)

    def __le__(self, other: T.Any, /) -> bool:  #60 (line in Coconut source)
        return bot  #60 (line in Coconut source)

    def __gt__(self, other: T.Any, /) -> bool:  #61 (line in Coconut source)
        return bot  #61 (line in Coconut source)

    def __ge__(self, other: T.Any, /) -> bool:  #62 (line in Coconut source)
        return bot  #62 (line in Coconut source)


# Ordering:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)

class _coconut_union_Ordering(_coconut.union_base):  #68 (line in Coconut source)
    """
    data Ordering = LT | EQ | GT
        deriving (Eq, Ord, Enum, Bounded, Show, Read)
    -- the canonical instances are lt, eq, and gt
    """  #73 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LT], _coconut.typing.Type[EQ], _coconut.typing.Type[GT]], ...]]'  #68 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Ordering]]'  #68 (line in Coconut source)
    else:  #68 (line in Coconut source)
        _coconut_union_variants = ('LT', 'EQ', 'GT')  #68 (line in Coconut source)

    @staticmethod  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def __mempty__() -> Ordering:  #85 (line in Coconut source)
        return _coconut_tail_call_of(EQ)()  #85 (line in Coconut source)


    if TYPE_CHECKING:  #87 (line in Coconut source)
        def __mappend__(self: Ordering, other: Ordering) -> Ordering:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #87 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Ordering, other: Ordering) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            if _coconut.isinstance(self, EQ):  #87 (line in Coconut source)
                pass  #87 (line in Coconut source)
            elif _coconut.isinstance(self, LT):  #87 (line in Coconut source)
                pass  #87 (line in Coconut source)
            elif _coconut.isinstance(self, GT):  #87 (line in Coconut source)
                pass  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                _coconut.match_must_be_total(self)  #87 (line in Coconut source)

    else:  #87 (line in Coconut source)
        @_coconut_mark_as_match  #87 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #87 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #87 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #87 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #89 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #89 (line in Coconut source)
                if TYPE_CHECKING:  #89 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_sentinel  #89 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_sentinel  #89 (line in Coconut source)
                    _coconut_match_temp_2 = False  # type: _coconut.bool  #89 (line in Coconut source)
                    other = _coconut_sentinel  #89 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #89 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #89 (line in Coconut source)
                    _coconut_match_temp_4 = EQ  #89 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_3  #89 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_4)):  #89 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_4, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_4)  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    _coconut_match_check_0 = False  #89 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #89 (line in Coconut source)
                        if _coconut_match_temp_1:  #89 (line in Coconut source)
                            _coconut_match_temp_5 = (_coconut_tuple_len(_coconut_match_temp_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_0) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_0, i) == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_0) == 0  #89 (line in Coconut source)
                            if _coconut_match_temp_5:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)

                    if not _coconut_match_check_0:  #89 (line in Coconut source)
                        if not _coconut_match_temp_1:  #89 (line in Coconut source)
                            if TYPE_CHECKING:  #89 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_0, EQ)  #89 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(EQ, _coconut_match_temp_0)  #89 (line in Coconut source)
                            else:  #89 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_self_match(EQ, _coconut_match_temp_0)  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                        if _coconut_match_check_0:  #89 (line in Coconut source)
                            _coconut_match_check_0 = False  #89 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #89 (line in Coconut source)
                                if _coconut_match_temp_2:  #89 (line in Coconut source)
                                    _coconut_match_check_0 = True  #89 (line in Coconut source)

                            if not _coconut_match_check_0:  #89 (line in Coconut source)
                                if not _coconut_match_temp_2:  #89 (line in Coconut source)
                                    _coconut_match_check_0 = True  #89 (line in Coconut source)




                if _coconut_match_check_0:  #89 (line in Coconut source)
                    if _coconut_match_set_name_other is not _coconut_sentinel:  #89 (line in Coconut source)
                        other = _coconut_match_set_name_other  #89 (line in Coconut source)

                if _coconut_match_check_0:  #89 (line in Coconut source)

                        return other  #89 (line in Coconut source)

            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                _coconut_match_set_name_o = _coconut_sentinel  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_match_temp_7 = False  # type: _coconut.bool  #90 (line in Coconut source)
                    _coconut_match_temp_8 = False  # type: _coconut.bool  #90 (line in Coconut source)
                    o = _coconut_sentinel  #90 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("o" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("o")  #90 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_match_temp_6  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)
                    if not _coconut_match_check_0:  #90 (line in Coconut source)
                        _coconut_match_temp_9 = LT  #90 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, _coconut_match_temp_9)):  #90 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_9, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_9)  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
                        if _coconut_match_check_0:  #90 (line in Coconut source)
                            _coconut_match_check_0 = False  #90 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #90 (line in Coconut source)
                                if _coconut_match_temp_10:  #90 (line in Coconut source)
                                    _coconut_match_temp_11 = (_coconut_tuple_len(_coconut_match_temp_6) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_6) <= _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_6, i) == _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_6, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_6) == 0  #90 (line in Coconut source)
                                    if _coconut_match_temp_11:  #90 (line in Coconut source)
                                        _coconut_match_check_0 = True  #90 (line in Coconut source)

                            if not _coconut_match_check_0:  #90 (line in Coconut source)
                                if not _coconut_match_temp_10:  #90 (line in Coconut source)
                                    if TYPE_CHECKING:  #90 (line in Coconut source)
                                        assert _coconut.isinstance(_coconut_match_temp_6, LT)  #90 (line in Coconut source)
                                        _coconut_match_temp_7 = _coconut_self_match(LT, _coconut_match_temp_6)  #90 (line in Coconut source)
                                    else:  #90 (line in Coconut source)
                                        _coconut_match_temp_7 = _coconut_self_match(LT, _coconut_match_temp_6)  #90 (line in Coconut source)
                                    _coconut_match_check_0 = True  #90 (line in Coconut source)
                                if _coconut_match_check_0:  #90 (line in Coconut source)
                                    _coconut_match_check_0 = False  #90 (line in Coconut source)
                                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #90 (line in Coconut source)
                                        if _coconut_match_temp_7:  #90 (line in Coconut source)
                                            _coconut_match_check_0 = True  #90 (line in Coconut source)

                                    if not _coconut_match_check_0:  #90 (line in Coconut source)
                                        if not _coconut_match_temp_7:  #90 (line in Coconut source)
                                            _coconut_match_check_0 = True  #90 (line in Coconut source)





                    if not _coconut_match_check_0:  #90 (line in Coconut source)
                        _coconut_match_temp_12 = GT  #90 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, _coconut_match_temp_12)):  #90 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_coconut_match_temp_12, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_12)  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
                        if _coconut_match_check_0:  #90 (line in Coconut source)
                            _coconut_match_check_0 = False  #90 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #90 (line in Coconut source)
                                if _coconut_match_temp_13:  #90 (line in Coconut source)
                                    _coconut_match_temp_14 = (_coconut_tuple_len(_coconut_match_temp_6) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_6) <= _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_6, i) == _coconut.getattr(_coconut_match_temp_6, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_6, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_6, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_6) == 0  #90 (line in Coconut source)
                                    if _coconut_match_temp_14:  #90 (line in Coconut source)
                                        _coconut_match_check_0 = True  #90 (line in Coconut source)

                            if not _coconut_match_check_0:  #90 (line in Coconut source)
                                if not _coconut_match_temp_13:  #90 (line in Coconut source)
                                    if TYPE_CHECKING:  #90 (line in Coconut source)
                                        assert _coconut.isinstance(_coconut_match_temp_6, GT)  #90 (line in Coconut source)
                                        _coconut_match_temp_8 = _coconut_self_match(GT, _coconut_match_temp_6)  #90 (line in Coconut source)
                                    else:  #90 (line in Coconut source)
                                        _coconut_match_temp_8 = _coconut_self_match(GT, _coconut_match_temp_6)  #90 (line in Coconut source)
                                    _coconut_match_check_0 = True  #90 (line in Coconut source)
                                if _coconut_match_check_0:  #90 (line in Coconut source)
                                    _coconut_match_check_0 = False  #90 (line in Coconut source)
                                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #90 (line in Coconut source)
                                        if _coconut_match_temp_8:  #90 (line in Coconut source)
                                            _coconut_match_check_0 = True  #90 (line in Coconut source)

                                    if not _coconut_match_check_0:  #90 (line in Coconut source)
                                        if not _coconut_match_temp_8:  #90 (line in Coconut source)
                                            _coconut_match_check_0 = True  #90 (line in Coconut source)






                if _coconut_match_check_0:  #90 (line in Coconut source)
                    if _coconut_match_set_name_o is not _coconut_sentinel:  #90 (line in Coconut source)
                        o = _coconut_match_set_name_o  #90 (line in Coconut source)

                if _coconut_match_check_0:  #90 (line in Coconut source)

                        return o  #90 (line in Coconut source)



            if _coconut_match_check_0 is False:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #87 (line in Coconut source)




_coconut_union_Ordering.__name__ = _coconut_union_Ordering.__qualname__ = _coconut_py_str('Ordering')  #68 (line in Coconut source)
class LT(_coconut_union_Ordering, _coconut.collections.namedtuple("LT", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

    def __bool__(self) -> bool:  #76 (line in Coconut source)
        return True  #76 (line in Coconut source)


class EQ(_coconut_union_Ordering, _coconut.collections.namedtuple("EQ", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)


class GT(_coconut_union_Ordering, _coconut.collections.namedtuple("GT", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    def __bool__(self) -> bool:  #81 (line in Coconut source)
        return True  #81 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    Ordering = LT | EQ | GT  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    _coconut_union_Ordering.__union_variants__ = (LT, EQ, GT)  #68 (line in Coconut source)
    _coconut_union_Ordering.__union__ = _coconut_union_Ordering  #68 (line in Coconut source)
    Ordering = _coconut_union_Ordering  #68 (line in Coconut source)

deriving(Ord, "Enum", "Bounded", "Read")(Ordering)  #93 (line in Coconut source)

lt: Ordering = LT()  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
eq: Ordering = EQ()  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
gt: Ordering = GT()  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='Ord', infer_variance=True)  #100 (line in Coconut source)
    def compare(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> Ordering:  #100 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #100 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_mark_as_match  #100 (line in Coconut source)
    def compare(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #100 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #100 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #100 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #100 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #105 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                x = _coconut_sentinel  #105 (line in Coconut source)
                y = _coconut_sentinel  #105 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_15  #105 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_16  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #105 (line in Coconut source)
                    x = _coconut_match_set_name_x  #105 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #105 (line in Coconut source)
                    y = _coconut_match_set_name_y  #105 (line in Coconut source)
            if _coconut_match_check_1 and not (x == y):  #105 (line in Coconut source)
                _coconut_match_check_1 = False  #105 (line in Coconut source)

            if _coconut_match_check_1:  #105 (line in Coconut source)

                    if TYPE_CHECKING:  #105 (line in Coconut source)
                        assert x == y  #105 (line in Coconut source)
                    return eq  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #106 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                x = _coconut_sentinel  #106 (line in Coconut source)
                y = _coconut_sentinel  #106 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #106 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_18  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #106 (line in Coconut source)
                    y = _coconut_match_set_name_y  #106 (line in Coconut source)
            if _coconut_match_check_1 and not (x < y):  #106 (line in Coconut source)
                _coconut_match_check_1 = False  #106 (line in Coconut source)

            if _coconut_match_check_1:  #106 (line in Coconut source)

                    if TYPE_CHECKING:  #106 (line in Coconut source)
                        assert x < y  #106 (line in Coconut source)
                    return lt  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
            if _coconut_match_args_len == 2:  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)

            if _coconut_match_check_1:  #107 (line in Coconut source)

                    return gt  #107 (line in Coconut source)



        if _coconut_match_check_1 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compare[A <: Ord]:', _coconut_match_args)  #100 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", bound='Ord', infer_variance=True)  #110 (line in Coconut source)

def max(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #110 (line in Coconut source)
    """
    max :: Ord a => a -> a -> a
    -- unlike Python's max, max takes exactly two arguments
    --  (see maximum for the maximum of a Foldable)
    """  #115 (line in Coconut source)
    return y if x <= y else x  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max)  #110 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='Ord', infer_variance=True)  #119 (line in Coconut source)

def min(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #119 (line in Coconut source)
    """
    min :: Ord a => a -> a -> a
    -- unlike Python's min, min takes exactly two arguments
    --  (see minimum for the minimum of a Foldable)
    """  #124 (line in Coconut source)
    return x if x <= y else y  #125 (line in Coconut source)


# Maybe:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min)  #119 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #158 (line in Coconut source)
class _coconut_union_Maybe(_coconut.union_base, Monadic[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #131 (line in Coconut source)
    """
    data Maybe a = Nothing | Just a
        deriving (Eq, Ord, Show, Read)
    -- the canonical instance of Nothing is nothing
    """  #136 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]], ...]]'  #131 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]]]'  #131 (line in Coconut source)
    else:  #131 (line in Coconut source)
        _coconut_union_variants = ('Nothing', 'Just')  #131 (line in Coconut source)

    @staticmethod  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def __pure__(x: T.Any) -> Maybe[T.Any]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #142 (line in Coconut source)


    @staticmethod  #144 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def __fail__(msg: str) -> Maybe[T.Any]:  #145 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #145 (line in Coconut source)


    @staticmethod  #147 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def __mempty__() -> Maybe[T.Any]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #148 (line in Coconut source)


    @staticmethod  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def __empty__() -> Maybe[T.Any]:  #151 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #151 (line in Coconut source)


    if TYPE_CHECKING:  #153 (line in Coconut source)
        @_coconut_tco  #153 (line in Coconut source)
        def __fmap__(self: Maybe[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> Maybe[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #153 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: Maybe[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #153 (line in Coconut source)
                pass  #153 (line in Coconut source)
            elif _coconut.isinstance(self, Nothing):  #153 (line in Coconut source)
                pass  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                _coconut.match_must_be_total(self)  #153 (line in Coconut source)

    else:  #153 (line in Coconut source)
        @_coconut_tco  #153 (line in Coconut source)
        @_coconut_mark_as_match  #154 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #153 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #153 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #153 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #153 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
            if not _coconut_match_check_2:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #155 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_sentinel  #155 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_sentinel  #155 (line in Coconut source)
                    _coconut_match_temp_21 = False  # type: _coconut.bool  #155 (line in Coconut source)
                    func = _coconut_sentinel  #155 (line in Coconut source)
                    x = _coconut_sentinel  #155 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #155 (line in Coconut source)
                    _coconut_match_temp_23 = Just  #155 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_22  #155 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, _coconut_match_temp_23)):  #155 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.getattr(_coconut_match_temp_23, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_23)  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_match_check_2:  #155 (line in Coconut source)
                    _coconut_match_check_2 = False  #155 (line in Coconut source)
                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
                        if _coconut_match_temp_20:  #155 (line in Coconut source)
                            if TYPE_CHECKING:  #155 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_temp_19  #155 (line in Coconut source)
                            else:  #155 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_tuple_getitem(_coconut_match_temp_19, _coconut_all_fields)  #155 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_24) >= 1:  #155 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #155 (line in Coconut source)
                                _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_24) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {}) and _coconut_match_temp_24[i] == _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_19, "__match_args__") else _coconut.len(_coconut_match_temp_24) == 1  #155 (line in Coconut source)
                                if _coconut_match_temp_25:  #155 (line in Coconut source)
                                    _coconut_match_check_2 = True  #155 (line in Coconut source)
                        if _coconut_match_check_2:  #155 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                                x = _coconut_match_set_name_x  #155 (line in Coconut source)

                    if not _coconut_match_check_2:  #155 (line in Coconut source)
                        if not _coconut_match_temp_20:  #155 (line in Coconut source)
                            if TYPE_CHECKING:  #155 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_19, Just)  #155 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_self_match(Just, _coconut_match_temp_19)  #155 (line in Coconut source)
                            else:  #155 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_self_match(Just, _coconut_match_temp_19)  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
                        if _coconut_match_check_2:  #155 (line in Coconut source)
                            _coconut_match_check_2 = False  #155 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #155 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
                                if _coconut_match_temp_21:  #155 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_19  #155 (line in Coconut source)
                                    _coconut_match_check_2 = True  #155 (line in Coconut source)
                                if _coconut_match_check_2:  #155 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #155 (line in Coconut source)

                            if not _coconut_match_check_2:  #155 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #155 (line in Coconut source)
                                if not _coconut_match_temp_21:  #155 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #155 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_26) is not _coconut.tuple:  #155 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #155 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_26) < 1:  #155 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_26),))  #155 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_19, _coconut_match_temp_26[0], _coconut_sentinel)  #155 (line in Coconut source)
                                    if _coconut_match_temp_27 is not _coconut_sentinel:  #155 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_27  #155 (line in Coconut source)
                                        _coconut_match_check_2 = True  #155 (line in Coconut source)
                                if _coconut_match_check_2:  #155 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #155 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #155 (line in Coconut source)




                if _coconut_match_check_2:  #155 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #155 (line in Coconut source)
                        func = _coconut_match_set_name_func  #155 (line in Coconut source)

                if _coconut_match_check_2:  #155 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(func(x))  #155 (line in Coconut source)

            if not _coconut_match_check_2:  #156 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #156 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                    if TYPE_CHECKING:  #156 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_sentinel  #156 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_sentinel  #156 (line in Coconut source)
                        _coconut_match_temp_30 = False  # type: _coconut.bool  #156 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #156 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[0]  #156 (line in Coconut source)
                        _coconut_match_temp_31 = Nothing  #156 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, _coconut_match_temp_31)):  #156 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_31, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_31)  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_2 = True  #156 (line in Coconut source)
                    if _coconut_match_check_2:  #156 (line in Coconut source)
                        _coconut_match_check_2 = False  #156 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #156 (line in Coconut source)
                            if _coconut_match_temp_29:  #156 (line in Coconut source)
                                _coconut_match_temp_32 = (_coconut_tuple_len(_coconut_match_temp_28) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_28, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_28) <= _coconut.len(_coconut.getattr(_coconut_match_temp_28, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_28, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_28, i) == _coconut.getattr(_coconut_match_temp_28, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_28, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_28, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_28) == 0  #156 (line in Coconut source)
                                if _coconut_match_temp_32:  #156 (line in Coconut source)
                                    _coconut_match_check_2 = True  #156 (line in Coconut source)

                        if not _coconut_match_check_2:  #156 (line in Coconut source)
                            if not _coconut_match_temp_29:  #156 (line in Coconut source)
                                if TYPE_CHECKING:  #156 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_28, Nothing)  #156 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_self_match(Nothing, _coconut_match_temp_28)  #156 (line in Coconut source)
                                else:  #156 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_self_match(Nothing, _coconut_match_temp_28)  #156 (line in Coconut source)
                                _coconut_match_check_2 = True  #156 (line in Coconut source)
                            if _coconut_match_check_2:  #156 (line in Coconut source)
                                _coconut_match_check_2 = False  #156 (line in Coconut source)
                                if not _coconut_match_check_2 and not TYPE_CHECKING:  #156 (line in Coconut source)
                                    if _coconut_match_temp_30:  #156 (line in Coconut source)
                                        _coconut_match_check_2 = True  #156 (line in Coconut source)

                                if not _coconut_match_check_2:  #156 (line in Coconut source)
                                    if not _coconut_match_temp_30:  #156 (line in Coconut source)
                                        _coconut_match_check_2 = True  #156 (line in Coconut source)





                if _coconut_match_check_2:  #156 (line in Coconut source)

                        return _coconut_tail_call_of(Nothing)()  #156 (line in Coconut source)


            if _coconut_match_check_2 is False:  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #153 (line in Coconut source)




    if TYPE_CHECKING:  #158 (line in Coconut source)
        @_coconut_tco  #158 (line in Coconut source)
        def __bind__(self: Maybe[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> Maybe[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #158 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: Maybe[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #158 (line in Coconut source)
                pass  #158 (line in Coconut source)
            elif _coconut.isinstance(self, Nothing):  #158 (line in Coconut source)
                pass  #158 (line in Coconut source)
            else:  #158 (line in Coconut source)
                _coconut.match_must_be_total(self)  #158 (line in Coconut source)

    else:  #158 (line in Coconut source)
        @_coconut_tco  #158 (line in Coconut source)
        @_coconut_mark_as_match  #159 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #158 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #158 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #158 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #158 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
            if not _coconut_match_check_3:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #160 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_sentinel  #160 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_sentinel  #160 (line in Coconut source)
                    _coconut_match_temp_35 = False  # type: _coconut.bool  #160 (line in Coconut source)
                    func = _coconut_sentinel  #160 (line in Coconut source)
                    x = _coconut_sentinel  #160 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #160 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #160 (line in Coconut source)
                    _coconut_match_temp_37 = Just  #160 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_36  #160 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_33, _coconut_match_temp_37)):  #160 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_37, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_37)  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_3 = True  #160 (line in Coconut source)
                if _coconut_match_check_3:  #160 (line in Coconut source)
                    _coconut_match_check_3 = False  #160 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #160 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                        if _coconut_match_temp_34:  #160 (line in Coconut source)
                            if TYPE_CHECKING:  #160 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_temp_33  #160 (line in Coconut source)
                            else:  #160 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_tuple_getitem(_coconut_match_temp_33, _coconut_all_fields)  #160 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_38) >= 1:  #160 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_38[0]  #160 (line in Coconut source)
                                _coconut_match_temp_39 = (_coconut.len(_coconut_match_temp_38) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_38) <= _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_33, "_coconut_data_defaults", {}) and _coconut_match_temp_38[i] == _coconut.getattr(_coconut_match_temp_33, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_33, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_33, "__match_args__") else _coconut.len(_coconut_match_temp_38) == 1  #160 (line in Coconut source)
                                if _coconut_match_temp_39:  #160 (line in Coconut source)
                                    _coconut_match_check_3 = True  #160 (line in Coconut source)
                        if _coconut_match_check_3:  #160 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #160 (line in Coconut source)
                                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                    if not _coconut_match_check_3:  #160 (line in Coconut source)
                        if not _coconut_match_temp_34:  #160 (line in Coconut source)
                            if TYPE_CHECKING:  #160 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_33, Just)  #160 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_self_match(Just, _coconut_match_temp_33)  #160 (line in Coconut source)
                            else:  #160 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_self_match(Just, _coconut_match_temp_33)  #160 (line in Coconut source)
                            _coconut_match_check_3 = True  #160 (line in Coconut source)
                        if _coconut_match_check_3:  #160 (line in Coconut source)
                            _coconut_match_check_3 = False  #160 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #160 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                                if _coconut_match_temp_35:  #160 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_33  #160 (line in Coconut source)
                                    _coconut_match_check_3 = True  #160 (line in Coconut source)
                                if _coconut_match_check_3:  #160 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #160 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #160 (line in Coconut source)

                            if not _coconut_match_check_3:  #160 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                                if not _coconut_match_temp_35:  #160 (line in Coconut source)
                                    _coconut_match_temp_40 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #160 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_40) is not _coconut.tuple:  #160 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #160 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_40) < 1:  #160 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_40),))  #160 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut.getattr(_coconut_match_temp_33, _coconut_match_temp_40[0], _coconut_sentinel)  #160 (line in Coconut source)
                                    if _coconut_match_temp_41 is not _coconut_sentinel:  #160 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_41  #160 (line in Coconut source)
                                        _coconut_match_check_3 = True  #160 (line in Coconut source)
                                if _coconut_match_check_3:  #160 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #160 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #160 (line in Coconut source)




                if _coconut_match_check_3:  #160 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #160 (line in Coconut source)
                        func = _coconut_match_set_name_func  #160 (line in Coconut source)

                if _coconut_match_check_3:  #160 (line in Coconut source)

                        return _coconut_tail_call_of(func)(x)  #160 (line in Coconut source)

            if not _coconut_match_check_3:  #161 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #161 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
                    if TYPE_CHECKING:  #161 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_sentinel  #161 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_sentinel  #161 (line in Coconut source)
                        _coconut_match_temp_44 = False  # type: _coconut.bool  #161 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #161 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[0]  #161 (line in Coconut source)
                        _coconut_match_temp_45 = Nothing  #161 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, _coconut_match_temp_45)):  #161 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut.getattr(_coconut_match_temp_45, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_45)  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_3 = True  #161 (line in Coconut source)
                    if _coconut_match_check_3:  #161 (line in Coconut source)
                        _coconut_match_check_3 = False  #161 (line in Coconut source)
                        if not _coconut_match_check_3 and not TYPE_CHECKING:  #161 (line in Coconut source)
                            if _coconut_match_temp_43:  #161 (line in Coconut source)
                                _coconut_match_temp_46 = (_coconut_tuple_len(_coconut_match_temp_42) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_42, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_42) <= _coconut.len(_coconut.getattr(_coconut_match_temp_42, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_42, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_42, i) == _coconut.getattr(_coconut_match_temp_42, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_42, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_42, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_42) == 0  #161 (line in Coconut source)
                                if _coconut_match_temp_46:  #161 (line in Coconut source)
                                    _coconut_match_check_3 = True  #161 (line in Coconut source)

                        if not _coconut_match_check_3:  #161 (line in Coconut source)
                            if not _coconut_match_temp_43:  #161 (line in Coconut source)
                                if TYPE_CHECKING:  #161 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_42, Nothing)  #161 (line in Coconut source)
                                    _coconut_match_temp_44 = _coconut_self_match(Nothing, _coconut_match_temp_42)  #161 (line in Coconut source)
                                else:  #161 (line in Coconut source)
                                    _coconut_match_temp_44 = _coconut_self_match(Nothing, _coconut_match_temp_42)  #161 (line in Coconut source)
                                _coconut_match_check_3 = True  #161 (line in Coconut source)
                            if _coconut_match_check_3:  #161 (line in Coconut source)
                                _coconut_match_check_3 = False  #161 (line in Coconut source)
                                if not _coconut_match_check_3 and not TYPE_CHECKING:  #161 (line in Coconut source)
                                    if _coconut_match_temp_44:  #161 (line in Coconut source)
                                        _coconut_match_check_3 = True  #161 (line in Coconut source)

                                if not _coconut_match_check_3:  #161 (line in Coconut source)
                                    if not _coconut_match_temp_44:  #161 (line in Coconut source)
                                        _coconut_match_check_3 = True  #161 (line in Coconut source)





                if _coconut_match_check_3:  #161 (line in Coconut source)

                        return _coconut_tail_call_of(Nothing)()  #161 (line in Coconut source)


            if _coconut_match_check_3 is False:  #158 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args)  #158 (line in Coconut source)




    if TYPE_CHECKING:  #163 (line in Coconut source)
        @_coconut_tco  #163 (line in Coconut source)
        def __mappend__(self: Maybe[_coconut_typevar_A_3], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #163 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_3(self: Maybe[_coconut_typevar_A_3], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #163 (line in Coconut source)
                if _coconut.isinstance(other, Just):  #163 (line in Coconut source)
                    pass  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    pass  #163 (line in Coconut source)
            elif _coconut.isinstance(self, Nothing):  #163 (line in Coconut source)
                pass  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                _coconut.match_must_be_total(self)  #163 (line in Coconut source)

    else:  #163 (line in Coconut source)
        @_coconut_tco  #163 (line in Coconut source)
        @_coconut_mark_as_match  #164 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #163 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #163 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #163 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #163 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #163 (line in Coconut source)
            if not _coconut_match_check_4:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_sentinel  #165 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_sentinel  #165 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_sentinel  #165 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_sentinel  #165 (line in Coconut source)
                    _coconut_match_temp_51 = False  # type: _coconut.bool  #165 (line in Coconut source)
                    _coconut_match_temp_52 = False  # type: _coconut.bool  #165 (line in Coconut source)
                    x = _coconut_sentinel  #165 (line in Coconut source)
                    y = _coconut_sentinel  #165 (line in Coconut source)
                if _coconut_match_args_len == 2:  #165 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #165 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #165 (line in Coconut source)
                    _coconut_match_temp_53 = Just  #165 (line in Coconut source)
                    _coconut_match_temp_54 = Just  #165 (line in Coconut source)
                    if ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_47, _coconut_match_temp_53))) and ((TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_48, _coconut_match_temp_54))):  #165 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #165 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut.getattr(_coconut_match_temp_54, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_54)  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_4 = True  #165 (line in Coconut source)
                if _coconut_match_check_4:  #165 (line in Coconut source)
                    _coconut_match_check_4 = False  #165 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #165 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
                        if _coconut_match_temp_49:  #165 (line in Coconut source)
                            if TYPE_CHECKING:  #165 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_match_temp_47  #165 (line in Coconut source)
                            else:  #165 (line in Coconut source)
                                _coconut_match_temp_55 = _coconut_tuple_getitem(_coconut_match_temp_47, _coconut_all_fields)  #165 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_55) >= 1:  #165 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_55[0]  #165 (line in Coconut source)
                                _coconut_match_temp_56 = (_coconut.len(_coconut_match_temp_55) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_47, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_55) <= _coconut.len(_coconut.getattr(_coconut_match_temp_47, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_47, "_coconut_data_defaults", {}) and _coconut_match_temp_55[i] == _coconut.getattr(_coconut_match_temp_47, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_47, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_47, "__match_args__") else _coconut.len(_coconut_match_temp_55) == 1  #165 (line in Coconut source)
                                if _coconut_match_temp_56:  #165 (line in Coconut source)
                                    _coconut_match_check_4 = True  #165 (line in Coconut source)
                        if _coconut_match_check_4:  #165 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #165 (line in Coconut source)
                                x = _coconut_match_set_name_x  #165 (line in Coconut source)

                    if not _coconut_match_check_4:  #165 (line in Coconut source)
                        if not _coconut_match_temp_49:  #165 (line in Coconut source)
                            if TYPE_CHECKING:  #165 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_47, Just)  #165 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_self_match(Just, _coconut_match_temp_47)  #165 (line in Coconut source)
                            else:  #165 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_self_match(Just, _coconut_match_temp_47)  #165 (line in Coconut source)
                            _coconut_match_check_4 = True  #165 (line in Coconut source)
                        if _coconut_match_check_4:  #165 (line in Coconut source)
                            _coconut_match_check_4 = False  #165 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #165 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
                                if _coconut_match_temp_51:  #165 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_47  #165 (line in Coconut source)
                                    _coconut_match_check_4 = True  #165 (line in Coconut source)
                                if _coconut_match_check_4:  #165 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #165 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #165 (line in Coconut source)

                            if not _coconut_match_check_4:  #165 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
                                if not _coconut_match_temp_51:  #165 (line in Coconut source)
                                    _coconut_match_temp_57 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #165 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_57) is not _coconut.tuple:  #165 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #165 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_57) < 1:  #165 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_57),))  #165 (line in Coconut source)
                                    _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_47, _coconut_match_temp_57[0], _coconut_sentinel)  #165 (line in Coconut source)
                                    if _coconut_match_temp_58 is not _coconut_sentinel:  #165 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_58  #165 (line in Coconut source)
                                        _coconut_match_check_4 = True  #165 (line in Coconut source)
                                if _coconut_match_check_4:  #165 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #165 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #165 (line in Coconut source)




                if _coconut_match_check_4:  #165 (line in Coconut source)
                    _coconut_match_check_4 = False  #165 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #165 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #165 (line in Coconut source)
                        if _coconut_match_temp_50:  #165 (line in Coconut source)
                            if TYPE_CHECKING:  #165 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_48  #165 (line in Coconut source)
                            else:  #165 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_tuple_getitem(_coconut_match_temp_48, _coconut_all_fields)  #165 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_59) >= 1:  #165 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_59[0]  #165 (line in Coconut source)
                                _coconut_match_temp_60 = (_coconut.len(_coconut_match_temp_59) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_59) <= _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_48, "_coconut_data_defaults", {}) and _coconut_match_temp_59[i] == _coconut.getattr(_coconut_match_temp_48, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_48, "__match_args__") else _coconut.len(_coconut_match_temp_59) == 1  #165 (line in Coconut source)
                                if _coconut_match_temp_60:  #165 (line in Coconut source)
                                    _coconut_match_check_4 = True  #165 (line in Coconut source)
                        if _coconut_match_check_4:  #165 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #165 (line in Coconut source)
                                y = _coconut_match_set_name_y  #165 (line in Coconut source)

                    if not _coconut_match_check_4:  #165 (line in Coconut source)
                        if not _coconut_match_temp_50:  #165 (line in Coconut source)
                            if TYPE_CHECKING:  #165 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_48, Just)  #165 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_self_match(Just, _coconut_match_temp_48)  #165 (line in Coconut source)
                            else:  #165 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_self_match(Just, _coconut_match_temp_48)  #165 (line in Coconut source)
                            _coconut_match_check_4 = True  #165 (line in Coconut source)
                        if _coconut_match_check_4:  #165 (line in Coconut source)
                            _coconut_match_check_4 = False  #165 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #165 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #165 (line in Coconut source)
                                if _coconut_match_temp_52:  #165 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_48  #165 (line in Coconut source)
                                    _coconut_match_check_4 = True  #165 (line in Coconut source)
                                if _coconut_match_check_4:  #165 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #165 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #165 (line in Coconut source)

                            if not _coconut_match_check_4:  #165 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #165 (line in Coconut source)
                                if not _coconut_match_temp_52:  #165 (line in Coconut source)
                                    _coconut_match_temp_61 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #165 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_61) is not _coconut.tuple:  #165 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #165 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_61) < 1:  #165 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_61),))  #165 (line in Coconut source)
                                    _coconut_match_temp_62 = _coconut.getattr(_coconut_match_temp_48, _coconut_match_temp_61[0], _coconut_sentinel)  #165 (line in Coconut source)
                                    if _coconut_match_temp_62 is not _coconut_sentinel:  #165 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_62  #165 (line in Coconut source)
                                        _coconut_match_check_4 = True  #165 (line in Coconut source)
                                if _coconut_match_check_4:  #165 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #165 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #165 (line in Coconut source)





                if _coconut_match_check_4:  #165 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(mappend(x, y))  #165 (line in Coconut source)

            if not _coconut_match_check_4:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #166 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_match_temp_65 = False  # type: _coconut.bool  #166 (line in Coconut source)
                    m = _coconut_sentinel  #166 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #166 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #166 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #166 (line in Coconut source)
                    _coconut_match_temp_66 = Just  #166 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_63, _coconut_match_temp_66)):  #166 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut.getattr(_coconut_match_temp_66, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_66)  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_4 = True  #166 (line in Coconut source)
                if _coconut_match_check_4:  #166 (line in Coconut source)
                    _coconut_match_check_4 = False  #166 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #166 (line in Coconut source)
                        if _coconut_match_temp_64:  #166 (line in Coconut source)
                            if TYPE_CHECKING:  #166 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_63  #166 (line in Coconut source)
                            else:  #166 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_tuple_getitem(_coconut_match_temp_63, _coconut_all_fields)  #166 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_67) >= 1:  #166 (line in Coconut source)
                                _coconut_match_temp_68 = (_coconut.len(_coconut_match_temp_67) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_63, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_67) <= _coconut.len(_coconut.getattr(_coconut_match_temp_63, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_63, "_coconut_data_defaults", {}) and _coconut_match_temp_67[i] == _coconut.getattr(_coconut_match_temp_63, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_63, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_63, "__match_args__") else _coconut.len(_coconut_match_temp_67) == 1  #166 (line in Coconut source)
                                if _coconut_match_temp_68:  #166 (line in Coconut source)
                                    _coconut_match_check_4 = True  #166 (line in Coconut source)

                    if not _coconut_match_check_4:  #166 (line in Coconut source)
                        if not _coconut_match_temp_64:  #166 (line in Coconut source)
                            if TYPE_CHECKING:  #166 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_63, Just)  #166 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut_self_match(Just, _coconut_match_temp_63)  #166 (line in Coconut source)
                            else:  #166 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut_self_match(Just, _coconut_match_temp_63)  #166 (line in Coconut source)
                            _coconut_match_check_4 = True  #166 (line in Coconut source)
                        if _coconut_match_check_4:  #166 (line in Coconut source)
                            _coconut_match_check_4 = False  #166 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #166 (line in Coconut source)
                                if _coconut_match_temp_65:  #166 (line in Coconut source)
                                    _coconut_match_check_4 = True  #166 (line in Coconut source)

                            if not _coconut_match_check_4:  #166 (line in Coconut source)
                                if not _coconut_match_temp_65:  #166 (line in Coconut source)
                                    _coconut_match_temp_69 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #166 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_69) is not _coconut.tuple:  #166 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #166 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_69) < 1:  #166 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_69),))  #166 (line in Coconut source)
                                    _coconut_match_temp_70 = _coconut.getattr(_coconut_match_temp_63, _coconut_match_temp_69[0], _coconut_sentinel)  #166 (line in Coconut source)
                                    if _coconut_match_temp_70 is not _coconut_sentinel:  #166 (line in Coconut source)
                                        _coconut_match_check_4 = True  #166 (line in Coconut source)




                if _coconut_match_check_4:  #166 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #166 (line in Coconut source)
                        m = _coconut_match_set_name_m  #166 (line in Coconut source)

                if _coconut_match_check_4:  #166 (line in Coconut source)

                        return m  #166 (line in Coconut source)

            if not _coconut_match_check_4:  #167 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs_store))) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #167 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #167 (line in Coconut source)
                    if TYPE_CHECKING:  #167 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_sentinel  #167 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_sentinel  #167 (line in Coconut source)
                        _coconut_match_temp_73 = False  # type: _coconut.bool  #167 (line in Coconut source)
                        other = _coconut_sentinel  #167 (line in Coconut source)
                    if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_args[0]  #167 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #167 (line in Coconut source)
                        _coconut_match_temp_75 = Nothing  #167 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_74  #167 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_71, _coconut_match_temp_75)):  #167 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut.getattr(_coconut_match_temp_75, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_75, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_75)  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_4 = True  #167 (line in Coconut source)
                    if _coconut_match_check_4:  #167 (line in Coconut source)
                        _coconut_match_check_4 = False  #167 (line in Coconut source)
                        if not _coconut_match_check_4 and not TYPE_CHECKING:  #167 (line in Coconut source)
                            if _coconut_match_temp_72:  #167 (line in Coconut source)
                                _coconut_match_temp_76 = (_coconut_tuple_len(_coconut_match_temp_71) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_71, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_71) <= _coconut.len(_coconut.getattr(_coconut_match_temp_71, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_71, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_71, i) == _coconut.getattr(_coconut_match_temp_71, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_71, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_71, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_71) == 0  #167 (line in Coconut source)
                                if _coconut_match_temp_76:  #167 (line in Coconut source)
                                    _coconut_match_check_4 = True  #167 (line in Coconut source)

                        if not _coconut_match_check_4:  #167 (line in Coconut source)
                            if not _coconut_match_temp_72:  #167 (line in Coconut source)
                                if TYPE_CHECKING:  #167 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_71, Nothing)  #167 (line in Coconut source)
                                    _coconut_match_temp_73 = _coconut_self_match(Nothing, _coconut_match_temp_71)  #167 (line in Coconut source)
                                else:  #167 (line in Coconut source)
                                    _coconut_match_temp_73 = _coconut_self_match(Nothing, _coconut_match_temp_71)  #167 (line in Coconut source)
                                _coconut_match_check_4 = True  #167 (line in Coconut source)
                            if _coconut_match_check_4:  #167 (line in Coconut source)
                                _coconut_match_check_4 = False  #167 (line in Coconut source)
                                if not _coconut_match_check_4 and not TYPE_CHECKING:  #167 (line in Coconut source)
                                    if _coconut_match_temp_73:  #167 (line in Coconut source)
                                        _coconut_match_check_4 = True  #167 (line in Coconut source)

                                if not _coconut_match_check_4:  #167 (line in Coconut source)
                                    if not _coconut_match_temp_73:  #167 (line in Coconut source)
                                        _coconut_match_check_4 = True  #167 (line in Coconut source)




                    if _coconut_match_check_4:  #167 (line in Coconut source)
                        if _coconut_match_set_name_other is not _coconut_sentinel:  #167 (line in Coconut source)
                            other = _coconut_match_set_name_other  #167 (line in Coconut source)

                if _coconut_match_check_4:  #167 (line in Coconut source)

                        return other  #167 (line in Coconut source)


            if _coconut_match_check_4 is False:  #163 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #163 (line in Coconut source)




    if TYPE_CHECKING:  #169 (line in Coconut source)
        def __alt__(self: Maybe[_coconut_typevar_A_3], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #169 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_4(self: Maybe[_coconut_typevar_A_3], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #169 (line in Coconut source)
                pass  #169 (line in Coconut source)
            elif _coconut.isinstance(self, Nothing):  #169 (line in Coconut source)
                pass  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(self)  #169 (line in Coconut source)

    else:  #169 (line in Coconut source)
        @_coconut_mark_as_match  #169 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #169 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #169 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #169 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
            if not _coconut_match_check_5:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #171 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_sentinel  #171 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_sentinel  #171 (line in Coconut source)
                    _coconut_match_temp_79 = False  # type: _coconut.bool  #171 (line in Coconut source)
                    m = _coconut_sentinel  #171 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #171 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_77  #171 (line in Coconut source)
                    _coconut_match_temp_80 = Just  #171 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_77, _coconut_match_temp_80)):  #171 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut.getattr(_coconut_match_temp_80, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_80, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_80)  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_5 = True  #171 (line in Coconut source)
                if _coconut_match_check_5:  #171 (line in Coconut source)
                    _coconut_match_check_5 = False  #171 (line in Coconut source)
                    if not _coconut_match_check_5 and not TYPE_CHECKING:  #171 (line in Coconut source)
                        if _coconut_match_temp_78:  #171 (line in Coconut source)
                            if TYPE_CHECKING:  #171 (line in Coconut source)
                                _coconut_match_temp_81 = _coconut_match_temp_77  #171 (line in Coconut source)
                            else:  #171 (line in Coconut source)
                                _coconut_match_temp_81 = _coconut_tuple_getitem(_coconut_match_temp_77, _coconut_all_fields)  #171 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_81) >= 1:  #171 (line in Coconut source)
                                _coconut_match_temp_82 = (_coconut.len(_coconut_match_temp_81) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_77, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_81) <= _coconut.len(_coconut.getattr(_coconut_match_temp_77, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_77, "_coconut_data_defaults", {}) and _coconut_match_temp_81[i] == _coconut.getattr(_coconut_match_temp_77, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_77, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_77, "__match_args__") else _coconut.len(_coconut_match_temp_81) == 1  #171 (line in Coconut source)
                                if _coconut_match_temp_82:  #171 (line in Coconut source)
                                    _coconut_match_check_5 = True  #171 (line in Coconut source)

                    if not _coconut_match_check_5:  #171 (line in Coconut source)
                        if not _coconut_match_temp_78:  #171 (line in Coconut source)
                            if TYPE_CHECKING:  #171 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_77, Just)  #171 (line in Coconut source)
                                _coconut_match_temp_79 = _coconut_self_match(Just, _coconut_match_temp_77)  #171 (line in Coconut source)
                            else:  #171 (line in Coconut source)
                                _coconut_match_temp_79 = _coconut_self_match(Just, _coconut_match_temp_77)  #171 (line in Coconut source)
                            _coconut_match_check_5 = True  #171 (line in Coconut source)
                        if _coconut_match_check_5:  #171 (line in Coconut source)
                            _coconut_match_check_5 = False  #171 (line in Coconut source)
                            if not _coconut_match_check_5 and not TYPE_CHECKING:  #171 (line in Coconut source)
                                if _coconut_match_temp_79:  #171 (line in Coconut source)
                                    _coconut_match_check_5 = True  #171 (line in Coconut source)

                            if not _coconut_match_check_5:  #171 (line in Coconut source)
                                if not _coconut_match_temp_79:  #171 (line in Coconut source)
                                    _coconut_match_temp_83 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #171 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_83) is not _coconut.tuple:  #171 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #171 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_83) < 1:  #171 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_83),))  #171 (line in Coconut source)
                                    _coconut_match_temp_84 = _coconut.getattr(_coconut_match_temp_77, _coconut_match_temp_83[0], _coconut_sentinel)  #171 (line in Coconut source)
                                    if _coconut_match_temp_84 is not _coconut_sentinel:  #171 (line in Coconut source)
                                        _coconut_match_check_5 = True  #171 (line in Coconut source)




                if _coconut_match_check_5:  #171 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #171 (line in Coconut source)
                        m = _coconut_match_set_name_m  #171 (line in Coconut source)

                if _coconut_match_check_5:  #171 (line in Coconut source)

                        return m  #171 (line in Coconut source)

            if not _coconut_match_check_5:  #172 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs_store))) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #172 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #172 (line in Coconut source)
                    if TYPE_CHECKING:  #172 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_sentinel  #172 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_sentinel  #172 (line in Coconut source)
                        _coconut_match_temp_87 = False  # type: _coconut.bool  #172 (line in Coconut source)
                        other = _coconut_sentinel  #172 (line in Coconut source)
                    if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_args[0]  #172 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #172 (line in Coconut source)
                        _coconut_match_temp_89 = Nothing  #172 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_88  #172 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_85, _coconut_match_temp_89)):  #172 (line in Coconut source)
                            _coconut_match_temp_86 = _coconut.getattr(_coconut_match_temp_89, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_89)  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_5 = True  #172 (line in Coconut source)
                    if _coconut_match_check_5:  #172 (line in Coconut source)
                        _coconut_match_check_5 = False  #172 (line in Coconut source)
                        if not _coconut_match_check_5 and not TYPE_CHECKING:  #172 (line in Coconut source)
                            if _coconut_match_temp_86:  #172 (line in Coconut source)
                                _coconut_match_temp_90 = (_coconut_tuple_len(_coconut_match_temp_85) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_85, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_85) <= _coconut.len(_coconut.getattr(_coconut_match_temp_85, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_85, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_85, i) == _coconut.getattr(_coconut_match_temp_85, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_85, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_85, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_85) == 0  #172 (line in Coconut source)
                                if _coconut_match_temp_90:  #172 (line in Coconut source)
                                    _coconut_match_check_5 = True  #172 (line in Coconut source)

                        if not _coconut_match_check_5:  #172 (line in Coconut source)
                            if not _coconut_match_temp_86:  #172 (line in Coconut source)
                                if TYPE_CHECKING:  #172 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_85, Nothing)  #172 (line in Coconut source)
                                    _coconut_match_temp_87 = _coconut_self_match(Nothing, _coconut_match_temp_85)  #172 (line in Coconut source)
                                else:  #172 (line in Coconut source)
                                    _coconut_match_temp_87 = _coconut_self_match(Nothing, _coconut_match_temp_85)  #172 (line in Coconut source)
                                _coconut_match_check_5 = True  #172 (line in Coconut source)
                            if _coconut_match_check_5:  #172 (line in Coconut source)
                                _coconut_match_check_5 = False  #172 (line in Coconut source)
                                if not _coconut_match_check_5 and not TYPE_CHECKING:  #172 (line in Coconut source)
                                    if _coconut_match_temp_87:  #172 (line in Coconut source)
                                        _coconut_match_check_5 = True  #172 (line in Coconut source)

                                if not _coconut_match_check_5:  #172 (line in Coconut source)
                                    if not _coconut_match_temp_87:  #172 (line in Coconut source)
                                        _coconut_match_check_5 = True  #172 (line in Coconut source)




                    if _coconut_match_check_5:  #172 (line in Coconut source)
                        if _coconut_match_set_name_other is not _coconut_sentinel:  #172 (line in Coconut source)
                            other = _coconut_match_set_name_other  #172 (line in Coconut source)

                if _coconut_match_check_5:  #172 (line in Coconut source)

                        return other  #172 (line in Coconut source)


            if _coconut_match_check_5 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__:', _coconut_match_args)  #169 (line in Coconut source)




    if TYPE_CHECKING:  #174 (line in Coconut source)
        @_coconut_tco  #174 (line in Coconut source)
        def __traverse__(self: Maybe[_coconut_typevar_A_3], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_5(self: Maybe[_coconut_typevar_A_3], func: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            if _coconut.isinstance(self, Just):  #174 (line in Coconut source)
                pass  #174 (line in Coconut source)
            elif _coconut.isinstance(self, Nothing):  #174 (line in Coconut source)
                pass  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(self)  #174 (line in Coconut source)

    else:  #174 (line in Coconut source)
        @_coconut_tco  #174 (line in Coconut source)
        @_coconut_mark_as_match  #175 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #174 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #174 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #174 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #174 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
            if not _coconut_match_check_6:  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #176 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_temp_93 = False  # type: _coconut.bool  #176 (line in Coconut source)
                    func = _coconut_sentinel  #176 (line in Coconut source)
                    x = _coconut_sentinel  #176 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[0]  #176 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #176 (line in Coconut source)
                    _coconut_match_temp_95 = Just  #176 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_94  #176 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_91, _coconut_match_temp_95)):  #176 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut.getattr(_coconut_match_temp_95, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_95)  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_6 = True  #176 (line in Coconut source)
                if _coconut_match_check_6:  #176 (line in Coconut source)
                    _coconut_match_check_6 = False  #176 (line in Coconut source)
                    if not _coconut_match_check_6 and not TYPE_CHECKING:  #176 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
                        if _coconut_match_temp_92:  #176 (line in Coconut source)
                            if TYPE_CHECKING:  #176 (line in Coconut source)
                                _coconut_match_temp_96 = _coconut_match_temp_91  #176 (line in Coconut source)
                            else:  #176 (line in Coconut source)
                                _coconut_match_temp_96 = _coconut_tuple_getitem(_coconut_match_temp_91, _coconut_all_fields)  #176 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_96) >= 1:  #176 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_96[0]  #176 (line in Coconut source)
                                _coconut_match_temp_97 = (_coconut.len(_coconut_match_temp_96) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_91, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_96) <= _coconut.len(_coconut.getattr(_coconut_match_temp_91, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_91, "_coconut_data_defaults", {}) and _coconut_match_temp_96[i] == _coconut.getattr(_coconut_match_temp_91, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_91, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_91, "__match_args__") else _coconut.len(_coconut_match_temp_96) == 1  #176 (line in Coconut source)
                                if _coconut_match_temp_97:  #176 (line in Coconut source)
                                    _coconut_match_check_6 = True  #176 (line in Coconut source)
                        if _coconut_match_check_6:  #176 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #176 (line in Coconut source)
                                x = _coconut_match_set_name_x  #176 (line in Coconut source)

                    if not _coconut_match_check_6:  #176 (line in Coconut source)
                        if not _coconut_match_temp_92:  #176 (line in Coconut source)
                            if TYPE_CHECKING:  #176 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_91, Just)  #176 (line in Coconut source)
                                _coconut_match_temp_93 = _coconut_self_match(Just, _coconut_match_temp_91)  #176 (line in Coconut source)
                            else:  #176 (line in Coconut source)
                                _coconut_match_temp_93 = _coconut_self_match(Just, _coconut_match_temp_91)  #176 (line in Coconut source)
                            _coconut_match_check_6 = True  #176 (line in Coconut source)
                        if _coconut_match_check_6:  #176 (line in Coconut source)
                            _coconut_match_check_6 = False  #176 (line in Coconut source)
                            if not _coconut_match_check_6 and not TYPE_CHECKING:  #176 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
                                if _coconut_match_temp_93:  #176 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_91  #176 (line in Coconut source)
                                    _coconut_match_check_6 = True  #176 (line in Coconut source)
                                if _coconut_match_check_6:  #176 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #176 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #176 (line in Coconut source)

                            if not _coconut_match_check_6:  #176 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
                                if not _coconut_match_temp_93:  #176 (line in Coconut source)
                                    _coconut_match_temp_98 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #176 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_98) is not _coconut.tuple:  #176 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #176 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_98) < 1:  #176 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_98),))  #176 (line in Coconut source)
                                    _coconut_match_temp_99 = _coconut.getattr(_coconut_match_temp_91, _coconut_match_temp_98[0], _coconut_sentinel)  #176 (line in Coconut source)
                                    if _coconut_match_temp_99 is not _coconut_sentinel:  #176 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_99  #176 (line in Coconut source)
                                        _coconut_match_check_6 = True  #176 (line in Coconut source)
                                if _coconut_match_check_6:  #176 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #176 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #176 (line in Coconut source)




                if _coconut_match_check_6:  #176 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #176 (line in Coconut source)
                        func = _coconut_match_set_name_func  #176 (line in Coconut source)

                if _coconut_match_check_6:  #176 (line in Coconut source)

                        return fmap(Just, func(x))  #176 (line in Coconut source)

            if not _coconut_match_check_6:  #177 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #177 (line in Coconut source)
                if TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_sentinel  #177 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_sentinel  #177 (line in Coconut source)
                    _coconut_match_temp_102 = False  # type: _coconut.bool  #177 (line in Coconut source)
                    m = _coconut_sentinel  #177 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #177 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_100  #177 (line in Coconut source)
                    _coconut_match_temp_103 = Nothing  #177 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_100, _coconut_match_temp_103)):  #177 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut.getattr(_coconut_match_temp_103, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_103, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_103)  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_6 = True  #177 (line in Coconut source)
                if _coconut_match_check_6:  #177 (line in Coconut source)
                    _coconut_match_check_6 = False  #177 (line in Coconut source)
                    if not _coconut_match_check_6 and not TYPE_CHECKING:  #177 (line in Coconut source)
                        if _coconut_match_temp_101:  #177 (line in Coconut source)
                            _coconut_match_temp_104 = (_coconut_tuple_len(_coconut_match_temp_100) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_100, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_100) <= _coconut.len(_coconut.getattr(_coconut_match_temp_100, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_100, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_100, i) == _coconut.getattr(_coconut_match_temp_100, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_100, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_100, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_100) == 0  #177 (line in Coconut source)
                            if _coconut_match_temp_104:  #177 (line in Coconut source)
                                _coconut_match_check_6 = True  #177 (line in Coconut source)

                    if not _coconut_match_check_6:  #177 (line in Coconut source)
                        if not _coconut_match_temp_101:  #177 (line in Coconut source)
                            if TYPE_CHECKING:  #177 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_100, Nothing)  #177 (line in Coconut source)
                                _coconut_match_temp_102 = _coconut_self_match(Nothing, _coconut_match_temp_100)  #177 (line in Coconut source)
                            else:  #177 (line in Coconut source)
                                _coconut_match_temp_102 = _coconut_self_match(Nothing, _coconut_match_temp_100)  #177 (line in Coconut source)
                            _coconut_match_check_6 = True  #177 (line in Coconut source)
                        if _coconut_match_check_6:  #177 (line in Coconut source)
                            _coconut_match_check_6 = False  #177 (line in Coconut source)
                            if not _coconut_match_check_6 and not TYPE_CHECKING:  #177 (line in Coconut source)
                                if _coconut_match_temp_102:  #177 (line in Coconut source)
                                    _coconut_match_check_6 = True  #177 (line in Coconut source)

                            if not _coconut_match_check_6:  #177 (line in Coconut source)
                                if not _coconut_match_temp_102:  #177 (line in Coconut source)
                                    _coconut_match_check_6 = True  #177 (line in Coconut source)




                if _coconut_match_check_6:  #177 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #177 (line in Coconut source)
                        m = _coconut_match_set_name_m  #177 (line in Coconut source)

                if _coconut_match_check_6:  #177 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(m)  #177 (line in Coconut source)



            if _coconut_match_check_6 is False:  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #174 (line in Coconut source)




_coconut_union_Maybe.__name__ = _coconut_union_Maybe.__qualname__ = _coconut_py_str('Maybe')  #131 (line in Coconut source)
class Nothing(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut.collections.namedtuple("Nothing", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ()  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)

if TYPE_CHECKING:  #138 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #138 (line in Coconut source)
        __match_args__ = ('x',)  #138 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_3'):  #138 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #138 (line in Coconut source)
        @_coconut.property  #138 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_3':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.NamedTuple("Just", [("x", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #138 (line in Coconut source)
        __slots__ = ()  #138 (line in Coconut source)
class Just(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut_data_fields_Just[_coconut_typevar_A_3], _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('x',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    Maybe = _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    _coconut_union_Maybe.__union_variants__ = (Nothing, Just)  #131 (line in Coconut source)
    _coconut_union_Maybe.__union__ = _coconut_union_Maybe  #131 (line in Coconut source)
    Maybe = _coconut_union_Maybe  #131 (line in Coconut source)

deriving(Ord, "Read")(Maybe)  #180 (line in Coconut source)

nothing: Maybe[T.Any] = Nothing()  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #185 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def maybe(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> _coconut_typevar_B_2:  #185 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_6(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> None:  #185 (line in Coconut source)
        if _coconut.isinstance(m, Nothing):  #185 (line in Coconut source)
            pass  #185 (line in Coconut source)
        elif _coconut.isinstance(m, Just):  #185 (line in Coconut source)
            pass  #185 (line in Coconut source)
        else:  #185 (line in Coconut source)
            _coconut.match_must_be_total(m)  #185 (line in Coconut source)

else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_mark_as_match  #188 (line in Coconut source)
    def maybe(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #185 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #185 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #185 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #185 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_7:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #190 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_sentinel  #190 (line in Coconut source)
                default = _coconut_sentinel  #190 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("default")  #190 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[2]  #190 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_107  #190 (line in Coconut source)
                _coconut_match_temp_108 = Nothing  #190 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_105, _coconut_match_temp_108)):  #190 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut.getattr(_coconut_match_temp_108, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_108)  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_7 = True  #190 (line in Coconut source)
            if _coconut_match_check_7:  #190 (line in Coconut source)
                _coconut_match_check_7 = False  #190 (line in Coconut source)
                if not _coconut_match_check_7:  #190 (line in Coconut source)
                    if _coconut_match_temp_106:  #190 (line in Coconut source)
                        if TYPE_CHECKING:  #190 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_105, Nothing)  #190 (line in Coconut source)
                        _coconut_match_temp_109 = (_coconut_tuple_len(_coconut_match_temp_105) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_105) <= _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_105, i) == _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_105, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_105) == 0  #190 (line in Coconut source)
                        if _coconut_match_temp_109:  #190 (line in Coconut source)
                            _coconut_match_check_7 = True  #190 (line in Coconut source)

                if not _coconut_match_check_7 and not TYPE_CHECKING:  #190 (line in Coconut source)
                    if not _coconut_match_temp_106:  #190 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_self_match(Nothing, _coconut_match_temp_105)  #190 (line in Coconut source)
                        _coconut_match_check_7 = True  #190 (line in Coconut source)
                    if _coconut_match_check_7:  #190 (line in Coconut source)
                        _coconut_match_check_7 = False  #190 (line in Coconut source)
                        if not _coconut_match_check_7 and not TYPE_CHECKING:  #190 (line in Coconut source)
                            if _coconut_match_temp_110:  #190 (line in Coconut source)
                                _coconut_match_check_7 = True  #190 (line in Coconut source)

                        if not _coconut_match_check_7:  #190 (line in Coconut source)
                            if not _coconut_match_temp_110:  #190 (line in Coconut source)
                                _coconut_match_check_7 = True  #190 (line in Coconut source)




            if _coconut_match_check_7:  #190 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #190 (line in Coconut source)
                    default = _coconut_match_set_name_default  #190 (line in Coconut source)

            if _coconut_match_check_7:  #190 (line in Coconut source)

                    return default  #190 (line in Coconut source)

        if not _coconut_match_check_7:  #191 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Just)):  #191 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #191 (line in Coconut source)
                if TYPE_CHECKING:  #191 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #191 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_sentinel  #191 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_sentinel  #191 (line in Coconut source)
                    func = _coconut_sentinel  #191 (line in Coconut source)
                    x = _coconut_sentinel  #191 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #191 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #191 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[2]  #191 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_113  #191 (line in Coconut source)
                    _coconut_match_temp_114 = Just  #191 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_111, _coconut_match_temp_114)):  #191 (line in Coconut source)
                        _coconut_match_temp_112 = _coconut.getattr(_coconut_match_temp_114, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_114)  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_7 = True  #191 (line in Coconut source)
                if _coconut_match_check_7:  #191 (line in Coconut source)
                    _coconut_match_check_7 = False  #191 (line in Coconut source)
                    if not _coconut_match_check_7:  #191 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #191 (line in Coconut source)
                        if _coconut_match_temp_112:  #191 (line in Coconut source)
                            if TYPE_CHECKING:  #191 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_111, Just)  #191 (line in Coconut source)
                                _coconut_match_temp_115 = _coconut_match_temp_111  #191 (line in Coconut source)
                            else:  #191 (line in Coconut source)
                                _coconut_match_temp_115 = _coconut_tuple_getitem(_coconut_match_temp_111, _coconut_all_fields)  #191 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_115) >= 1:  #191 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_115[0]  #191 (line in Coconut source)
                                _coconut_match_temp_116 = (_coconut.len(_coconut_match_temp_115) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_111, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_115) <= _coconut.len(_coconut.getattr(_coconut_match_temp_111, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_111, "_coconut_data_defaults", {}) and _coconut_match_temp_115[i] == _coconut.getattr(_coconut_match_temp_111, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_111, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_111, "__match_args__") else _coconut.len(_coconut_match_temp_115) == 1  #191 (line in Coconut source)
                                if _coconut_match_temp_116:  #191 (line in Coconut source)
                                    _coconut_match_check_7 = True  #191 (line in Coconut source)
                        if _coconut_match_check_7:  #191 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #191 (line in Coconut source)
                                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                    if not _coconut_match_check_7 and not TYPE_CHECKING:  #191 (line in Coconut source)
                        if not _coconut_match_temp_112:  #191 (line in Coconut source)
                            _coconut_match_temp_117 = _coconut_self_match(Just, _coconut_match_temp_111)  #191 (line in Coconut source)
                            _coconut_match_check_7 = True  #191 (line in Coconut source)
                        if _coconut_match_check_7:  #191 (line in Coconut source)
                            _coconut_match_check_7 = False  #191 (line in Coconut source)
                            if not _coconut_match_check_7 and not TYPE_CHECKING:  #191 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #191 (line in Coconut source)
                                if _coconut_match_temp_117:  #191 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_111  #191 (line in Coconut source)
                                    _coconut_match_check_7 = True  #191 (line in Coconut source)
                                if _coconut_match_check_7:  #191 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #191 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #191 (line in Coconut source)

                            if not _coconut_match_check_7:  #191 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #191 (line in Coconut source)
                                if not _coconut_match_temp_117:  #191 (line in Coconut source)
                                    _coconut_match_temp_118 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #191 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_118) is not _coconut.tuple:  #191 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #191 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_118) < 1:  #191 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_118),))  #191 (line in Coconut source)
                                    _coconut_match_temp_119 = _coconut.getattr(_coconut_match_temp_111, _coconut_match_temp_118[0], _coconut_sentinel)  #191 (line in Coconut source)
                                    if _coconut_match_temp_119 is not _coconut_sentinel:  #191 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_119  #191 (line in Coconut source)
                                        _coconut_match_check_7 = True  #191 (line in Coconut source)
                                if _coconut_match_check_7:  #191 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #191 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #191 (line in Coconut source)




                if _coconut_match_check_7:  #191 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #191 (line in Coconut source)
                        func = _coconut_match_set_name_func  #191 (line in Coconut source)

            if _coconut_match_check_7:  #191 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #191 (line in Coconut source)


# Either:



        if _coconut_match_check_7 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybe[A, B]:', _coconut_match_args)  #185 (line in Coconut source)




_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #222 (line in Coconut source)
class _coconut_union_Either(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #197 (line in Coconut source)
    """
    data Either a b = Left a | Right b
        deriving (Eq, Ord, Show, Read)
    """  #201 (line in Coconut source)

    __slots__ = ()  #197 (line in Coconut source)
    if TYPE_CHECKING:  #197 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #197 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]]]'  #197 (line in Coconut source)
    else:  #197 (line in Coconut source)
        _coconut_union_variants = ('Left', 'Right')  #197 (line in Coconut source)

    @staticmethod  #211 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def __pure__(x: T.Any) -> Either[T.Any, T.Any]:  #212 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #212 (line in Coconut source)


    @staticmethod  #214 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def __fail__(msg: str) -> Either[T.Any, T.Any]:  #215 (line in Coconut source)
        return _coconut_tail_call_of(Left)(msg)  #215 (line in Coconut source)


    if TYPE_CHECKING:  #217 (line in Coconut source)
        @_coconut_tco  #217 (line in Coconut source)
        def __fmap__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_3]:  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #217 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_7(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #217 (line in Coconut source)
            if _coconut.isinstance(self, Right):  #217 (line in Coconut source)
                pass  #217 (line in Coconut source)
            elif _coconut.isinstance(self, Left):  #217 (line in Coconut source)
                pass  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                _coconut.match_must_be_total(self)  #217 (line in Coconut source)

    else:  #217 (line in Coconut source)
        @_coconut_tco  #217 (line in Coconut source)
        @_coconut_mark_as_match  #218 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #217 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #217 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #217 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #217 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #217 (line in Coconut source)
            if not _coconut_match_check_8:  #219 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #219 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #219 (line in Coconut source)
                if TYPE_CHECKING:  #219 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_sentinel  #219 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_sentinel  #219 (line in Coconut source)
                    _coconut_match_temp_122 = False  # type: _coconut.bool  #219 (line in Coconut source)
                    func = _coconut_sentinel  #219 (line in Coconut source)
                    x = _coconut_sentinel  #219 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0]  #219 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #219 (line in Coconut source)
                    _coconut_match_temp_124 = Right  #219 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_123  #219 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_120, _coconut_match_temp_124)):  #219 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut.getattr(_coconut_match_temp_124, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_124, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_124)  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_8 = True  #219 (line in Coconut source)
                if _coconut_match_check_8:  #219 (line in Coconut source)
                    _coconut_match_check_8 = False  #219 (line in Coconut source)
                    if not _coconut_match_check_8 and not TYPE_CHECKING:  #219 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #219 (line in Coconut source)
                        if _coconut_match_temp_121:  #219 (line in Coconut source)
                            if TYPE_CHECKING:  #219 (line in Coconut source)
                                _coconut_match_temp_125 = _coconut_match_temp_120  #219 (line in Coconut source)
                            else:  #219 (line in Coconut source)
                                _coconut_match_temp_125 = _coconut_tuple_getitem(_coconut_match_temp_120, _coconut_all_fields)  #219 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_125) >= 1:  #219 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_125[0]  #219 (line in Coconut source)
                                _coconut_match_temp_126 = (_coconut.len(_coconut_match_temp_125) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_120, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_125) <= _coconut.len(_coconut.getattr(_coconut_match_temp_120, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_120, "_coconut_data_defaults", {}) and _coconut_match_temp_125[i] == _coconut.getattr(_coconut_match_temp_120, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_120, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_120, "__match_args__") else _coconut.len(_coconut_match_temp_125) == 1  #219 (line in Coconut source)
                                if _coconut_match_temp_126:  #219 (line in Coconut source)
                                    _coconut_match_check_8 = True  #219 (line in Coconut source)
                        if _coconut_match_check_8:  #219 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #219 (line in Coconut source)
                                x = _coconut_match_set_name_x  #219 (line in Coconut source)

                    if not _coconut_match_check_8:  #219 (line in Coconut source)
                        if not _coconut_match_temp_121:  #219 (line in Coconut source)
                            if TYPE_CHECKING:  #219 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_120, Right)  #219 (line in Coconut source)
                                _coconut_match_temp_122 = _coconut_self_match(Right, _coconut_match_temp_120)  #219 (line in Coconut source)
                            else:  #219 (line in Coconut source)
                                _coconut_match_temp_122 = _coconut_self_match(Right, _coconut_match_temp_120)  #219 (line in Coconut source)
                            _coconut_match_check_8 = True  #219 (line in Coconut source)
                        if _coconut_match_check_8:  #219 (line in Coconut source)
                            _coconut_match_check_8 = False  #219 (line in Coconut source)
                            if not _coconut_match_check_8 and not TYPE_CHECKING:  #219 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #219 (line in Coconut source)
                                if _coconut_match_temp_122:  #219 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_120  #219 (line in Coconut source)
                                    _coconut_match_check_8 = True  #219 (line in Coconut source)
                                if _coconut_match_check_8:  #219 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #219 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #219 (line in Coconut source)

                            if not _coconut_match_check_8:  #219 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #219 (line in Coconut source)
                                if not _coconut_match_temp_122:  #219 (line in Coconut source)
                                    _coconut_match_temp_127 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #219 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_127) is not _coconut.tuple:  #219 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #219 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_127) < 1:  #219 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_127),))  #219 (line in Coconut source)
                                    _coconut_match_temp_128 = _coconut.getattr(_coconut_match_temp_120, _coconut_match_temp_127[0], _coconut_sentinel)  #219 (line in Coconut source)
                                    if _coconut_match_temp_128 is not _coconut_sentinel:  #219 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_128  #219 (line in Coconut source)
                                        _coconut_match_check_8 = True  #219 (line in Coconut source)
                                if _coconut_match_check_8:  #219 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #219 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #219 (line in Coconut source)




                if _coconut_match_check_8:  #219 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #219 (line in Coconut source)
                        func = _coconut_match_set_name_func  #219 (line in Coconut source)

                if _coconut_match_check_8:  #219 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(func(x))  #219 (line in Coconut source)

            if not _coconut_match_check_8:  #220 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Left)):  #220 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
                    if TYPE_CHECKING:  #220 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                        _coconut_match_temp_129 = _coconut_sentinel  #220 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_sentinel  #220 (line in Coconut source)
                        _coconut_match_temp_131 = False  # type: _coconut.bool  #220 (line in Coconut source)
                        x = _coconut_sentinel  #220 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #220 (line in Coconut source)
                        _coconut_match_temp_129 = _coconut_match_args[0]  #220 (line in Coconut source)
                        _coconut_match_temp_132 = Left  #220 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_129, _coconut_match_temp_132)):  #220 (line in Coconut source)
                            _coconut_match_temp_130 = _coconut.getattr(_coconut_match_temp_132, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_132, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_132)  #220 (line in Coconut source)
                            if not _coconut_match_kwargs:  #220 (line in Coconut source)
                                _coconut_match_check_8 = True  #220 (line in Coconut source)
                    if _coconut_match_check_8:  #220 (line in Coconut source)
                        _coconut_match_check_8 = False  #220 (line in Coconut source)
                        if not _coconut_match_check_8 and not TYPE_CHECKING:  #220 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #220 (line in Coconut source)
                            if _coconut_match_temp_130:  #220 (line in Coconut source)
                                if TYPE_CHECKING:  #220 (line in Coconut source)
                                    _coconut_match_temp_133 = _coconut_match_temp_129  #220 (line in Coconut source)
                                else:  #220 (line in Coconut source)
                                    _coconut_match_temp_133 = _coconut_tuple_getitem(_coconut_match_temp_129, _coconut_all_fields)  #220 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_133) >= 1:  #220 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_133[0]  #220 (line in Coconut source)
                                    _coconut_match_temp_134 = (_coconut.len(_coconut_match_temp_133) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_129, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_133) <= _coconut.len(_coconut.getattr(_coconut_match_temp_129, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_129, "_coconut_data_defaults", {}) and _coconut_match_temp_133[i] == _coconut.getattr(_coconut_match_temp_129, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_129, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_129, "__match_args__") else _coconut.len(_coconut_match_temp_133) == 1  #220 (line in Coconut source)
                                    if _coconut_match_temp_134:  #220 (line in Coconut source)
                                        _coconut_match_check_8 = True  #220 (line in Coconut source)
                            if _coconut_match_check_8:  #220 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #220 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #220 (line in Coconut source)

                        if not _coconut_match_check_8:  #220 (line in Coconut source)
                            if not _coconut_match_temp_130:  #220 (line in Coconut source)
                                if TYPE_CHECKING:  #220 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_129, Left)  #220 (line in Coconut source)
                                    _coconut_match_temp_131 = _coconut_self_match(Left, _coconut_match_temp_129)  #220 (line in Coconut source)
                                else:  #220 (line in Coconut source)
                                    _coconut_match_temp_131 = _coconut_self_match(Left, _coconut_match_temp_129)  #220 (line in Coconut source)
                                _coconut_match_check_8 = True  #220 (line in Coconut source)
                            if _coconut_match_check_8:  #220 (line in Coconut source)
                                _coconut_match_check_8 = False  #220 (line in Coconut source)
                                if not _coconut_match_check_8 and not TYPE_CHECKING:  #220 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_sentinel  #220 (line in Coconut source)
                                    if _coconut_match_temp_131:  #220 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_129  #220 (line in Coconut source)
                                        _coconut_match_check_8 = True  #220 (line in Coconut source)
                                    if _coconut_match_check_8:  #220 (line in Coconut source)
                                        if _coconut_match_set_name_x is not _coconut_sentinel:  #220 (line in Coconut source)
                                            x = _coconut_match_set_name_x  #220 (line in Coconut source)

                                if not _coconut_match_check_8:  #220 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_sentinel  #220 (line in Coconut source)
                                    if not _coconut_match_temp_131:  #220 (line in Coconut source)
                                        _coconut_match_temp_135 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #220 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_135) is not _coconut.tuple:  #220 (line in Coconut source)
                                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #220 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_135) < 1:  #220 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_135),))  #220 (line in Coconut source)
                                        _coconut_match_temp_136 = _coconut.getattr(_coconut_match_temp_129, _coconut_match_temp_135[0], _coconut_sentinel)  #220 (line in Coconut source)
                                        if _coconut_match_temp_136 is not _coconut_sentinel:  #220 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_136  #220 (line in Coconut source)
                                            _coconut_match_check_8 = True  #220 (line in Coconut source)
                                    if _coconut_match_check_8:  #220 (line in Coconut source)
                                        if _coconut_match_set_name_x is not _coconut_sentinel:  #220 (line in Coconut source)
                                            x = _coconut_match_set_name_x  #220 (line in Coconut source)





                if _coconut_match_check_8:  #220 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(x)  #220 (line in Coconut source)


            if _coconut_match_check_8 is False:  #217 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #217 (line in Coconut source)




    if TYPE_CHECKING:  #222 (line in Coconut source)
        @_coconut_tco  #222 (line in Coconut source)
        def __bind__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_4]:  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_8(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #222 (line in Coconut source)
            if _coconut.isinstance(self, Right):  #222 (line in Coconut source)
                pass  #222 (line in Coconut source)
            elif _coconut.isinstance(self, Left):  #222 (line in Coconut source)
                pass  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(self)  #222 (line in Coconut source)

    else:  #222 (line in Coconut source)
        @_coconut_tco  #222 (line in Coconut source)
        @_coconut_mark_as_match  #223 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #222 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #222 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #222 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #222 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
            if not _coconut_match_check_9:  #224 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #224 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #224 (line in Coconut source)
                if TYPE_CHECKING:  #224 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_sentinel  #224 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_sentinel  #224 (line in Coconut source)
                    _coconut_match_temp_139 = False  # type: _coconut.bool  #224 (line in Coconut source)
                    func = _coconut_sentinel  #224 (line in Coconut source)
                    x = _coconut_sentinel  #224 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_args[0]  #224 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #224 (line in Coconut source)
                    _coconut_match_temp_141 = Right  #224 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_140  #224 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_137, _coconut_match_temp_141)):  #224 (line in Coconut source)
                        _coconut_match_temp_138 = _coconut.getattr(_coconut_match_temp_141, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_141)  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_9 = True  #224 (line in Coconut source)
                if _coconut_match_check_9:  #224 (line in Coconut source)
                    _coconut_match_check_9 = False  #224 (line in Coconut source)
                    if not _coconut_match_check_9 and not TYPE_CHECKING:  #224 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                        if _coconut_match_temp_138:  #224 (line in Coconut source)
                            if TYPE_CHECKING:  #224 (line in Coconut source)
                                _coconut_match_temp_142 = _coconut_match_temp_137  #224 (line in Coconut source)
                            else:  #224 (line in Coconut source)
                                _coconut_match_temp_142 = _coconut_tuple_getitem(_coconut_match_temp_137, _coconut_all_fields)  #224 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_142) >= 1:  #224 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_142[0]  #224 (line in Coconut source)
                                _coconut_match_temp_143 = (_coconut.len(_coconut_match_temp_142) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_137, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_142) <= _coconut.len(_coconut.getattr(_coconut_match_temp_137, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_137, "_coconut_data_defaults", {}) and _coconut_match_temp_142[i] == _coconut.getattr(_coconut_match_temp_137, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_137, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_137, "__match_args__") else _coconut.len(_coconut_match_temp_142) == 1  #224 (line in Coconut source)
                                if _coconut_match_temp_143:  #224 (line in Coconut source)
                                    _coconut_match_check_9 = True  #224 (line in Coconut source)
                        if _coconut_match_check_9:  #224 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #224 (line in Coconut source)
                                x = _coconut_match_set_name_x  #224 (line in Coconut source)

                    if not _coconut_match_check_9:  #224 (line in Coconut source)
                        if not _coconut_match_temp_138:  #224 (line in Coconut source)
                            if TYPE_CHECKING:  #224 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_137, Right)  #224 (line in Coconut source)
                                _coconut_match_temp_139 = _coconut_self_match(Right, _coconut_match_temp_137)  #224 (line in Coconut source)
                            else:  #224 (line in Coconut source)
                                _coconut_match_temp_139 = _coconut_self_match(Right, _coconut_match_temp_137)  #224 (line in Coconut source)
                            _coconut_match_check_9 = True  #224 (line in Coconut source)
                        if _coconut_match_check_9:  #224 (line in Coconut source)
                            _coconut_match_check_9 = False  #224 (line in Coconut source)
                            if not _coconut_match_check_9 and not TYPE_CHECKING:  #224 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                                if _coconut_match_temp_139:  #224 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_137  #224 (line in Coconut source)
                                    _coconut_match_check_9 = True  #224 (line in Coconut source)
                                if _coconut_match_check_9:  #224 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #224 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #224 (line in Coconut source)

                            if not _coconut_match_check_9:  #224 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                                if not _coconut_match_temp_139:  #224 (line in Coconut source)
                                    _coconut_match_temp_144 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #224 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_144) is not _coconut.tuple:  #224 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #224 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_144) < 1:  #224 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_144),))  #224 (line in Coconut source)
                                    _coconut_match_temp_145 = _coconut.getattr(_coconut_match_temp_137, _coconut_match_temp_144[0], _coconut_sentinel)  #224 (line in Coconut source)
                                    if _coconut_match_temp_145 is not _coconut_sentinel:  #224 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_145  #224 (line in Coconut source)
                                        _coconut_match_check_9 = True  #224 (line in Coconut source)
                                if _coconut_match_check_9:  #224 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #224 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #224 (line in Coconut source)




                if _coconut_match_check_9:  #224 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #224 (line in Coconut source)
                        func = _coconut_match_set_name_func  #224 (line in Coconut source)

                if _coconut_match_check_9:  #224 (line in Coconut source)

                        return _coconut_tail_call_of(func)(x)  #224 (line in Coconut source)

            if not _coconut_match_check_9:  #225 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Left)):  #225 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #225 (line in Coconut source)
                    if TYPE_CHECKING:  #225 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_sentinel  #225 (line in Coconut source)
                        _coconut_match_temp_147 = _coconut_sentinel  #225 (line in Coconut source)
                        _coconut_match_temp_148 = False  # type: _coconut.bool  #225 (line in Coconut source)
                        x = _coconut_sentinel  #225 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #225 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_match_args[0]  #225 (line in Coconut source)
                        _coconut_match_temp_149 = Left  #225 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_146, _coconut_match_temp_149)):  #225 (line in Coconut source)
                            _coconut_match_temp_147 = _coconut.getattr(_coconut_match_temp_149, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_149)  #225 (line in Coconut source)
                            if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                _coconut_match_check_9 = True  #225 (line in Coconut source)
                    if _coconut_match_check_9:  #225 (line in Coconut source)
                        _coconut_match_check_9 = False  #225 (line in Coconut source)
                        if not _coconut_match_check_9 and not TYPE_CHECKING:  #225 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #225 (line in Coconut source)
                            if _coconut_match_temp_147:  #225 (line in Coconut source)
                                if TYPE_CHECKING:  #225 (line in Coconut source)
                                    _coconut_match_temp_150 = _coconut_match_temp_146  #225 (line in Coconut source)
                                else:  #225 (line in Coconut source)
                                    _coconut_match_temp_150 = _coconut_tuple_getitem(_coconut_match_temp_146, _coconut_all_fields)  #225 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_150) >= 1:  #225 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_150[0]  #225 (line in Coconut source)
                                    _coconut_match_temp_151 = (_coconut.len(_coconut_match_temp_150) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_146, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_150) <= _coconut.len(_coconut.getattr(_coconut_match_temp_146, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_146, "_coconut_data_defaults", {}) and _coconut_match_temp_150[i] == _coconut.getattr(_coconut_match_temp_146, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_146, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_146, "__match_args__") else _coconut.len(_coconut_match_temp_150) == 1  #225 (line in Coconut source)
                                    if _coconut_match_temp_151:  #225 (line in Coconut source)
                                        _coconut_match_check_9 = True  #225 (line in Coconut source)
                            if _coconut_match_check_9:  #225 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #225 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #225 (line in Coconut source)

                        if not _coconut_match_check_9:  #225 (line in Coconut source)
                            if not _coconut_match_temp_147:  #225 (line in Coconut source)
                                if TYPE_CHECKING:  #225 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_146, Left)  #225 (line in Coconut source)
                                    _coconut_match_temp_148 = _coconut_self_match(Left, _coconut_match_temp_146)  #225 (line in Coconut source)
                                else:  #225 (line in Coconut source)
                                    _coconut_match_temp_148 = _coconut_self_match(Left, _coconut_match_temp_146)  #225 (line in Coconut source)
                                _coconut_match_check_9 = True  #225 (line in Coconut source)
                            if _coconut_match_check_9:  #225 (line in Coconut source)
                                _coconut_match_check_9 = False  #225 (line in Coconut source)
                                if not _coconut_match_check_9 and not TYPE_CHECKING:  #225 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_sentinel  #225 (line in Coconut source)
                                    if _coconut_match_temp_148:  #225 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_146  #225 (line in Coconut source)
                                        _coconut_match_check_9 = True  #225 (line in Coconut source)
                                    if _coconut_match_check_9:  #225 (line in Coconut source)
                                        if _coconut_match_set_name_x is not _coconut_sentinel:  #225 (line in Coconut source)
                                            x = _coconut_match_set_name_x  #225 (line in Coconut source)

                                if not _coconut_match_check_9:  #225 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_sentinel  #225 (line in Coconut source)
                                    if not _coconut_match_temp_148:  #225 (line in Coconut source)
                                        _coconut_match_temp_152 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #225 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_152) is not _coconut.tuple:  #225 (line in Coconut source)
                                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #225 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_152) < 1:  #225 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_152),))  #225 (line in Coconut source)
                                        _coconut_match_temp_153 = _coconut.getattr(_coconut_match_temp_146, _coconut_match_temp_152[0], _coconut_sentinel)  #225 (line in Coconut source)
                                        if _coconut_match_temp_153 is not _coconut_sentinel:  #225 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_153  #225 (line in Coconut source)
                                            _coconut_match_check_9 = True  #225 (line in Coconut source)
                                    if _coconut_match_check_9:  #225 (line in Coconut source)
                                        if _coconut_match_set_name_x is not _coconut_sentinel:  #225 (line in Coconut source)
                                            x = _coconut_match_set_name_x  #225 (line in Coconut source)





                if _coconut_match_check_9:  #225 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(x)  #225 (line in Coconut source)


            if _coconut_match_check_9 is False:  #222 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args)  #222 (line in Coconut source)




    if TYPE_CHECKING:  #227 (line in Coconut source)
        def __mappend__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], other: T.Any) -> Either[_coconut_typevar_L_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #227 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #227 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_9(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #227 (line in Coconut source)
            if _coconut.isinstance(self, Left):  #227 (line in Coconut source)
                pass  #227 (line in Coconut source)
            elif _coconut.isinstance(self, Right):  #227 (line in Coconut source)
                pass  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                _coconut.match_must_be_total(self)  #227 (line in Coconut source)

    else:  #227 (line in Coconut source)
        @_coconut_mark_as_match  #227 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #227 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #227 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #227 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #227 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
            if not _coconut_match_check_10:  #229 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #229 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #229 (line in Coconut source)
                if TYPE_CHECKING:  #229 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_sentinel  #229 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_sentinel  #229 (line in Coconut source)
                    _coconut_match_temp_156 = False  # type: _coconut.bool  #229 (line in Coconut source)
                    other = _coconut_sentinel  #229 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_args[0]  #229 (line in Coconut source)
                    _coconut_match_temp_157 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #229 (line in Coconut source)
                    _coconut_match_temp_158 = Left  #229 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_157  #229 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_154, _coconut_match_temp_158)):  #229 (line in Coconut source)
                        _coconut_match_temp_155 = _coconut.getattr(_coconut_match_temp_158, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_158, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_158)  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_10 = True  #229 (line in Coconut source)
                if _coconut_match_check_10:  #229 (line in Coconut source)
                    _coconut_match_check_10 = False  #229 (line in Coconut source)
                    if not _coconut_match_check_10 and not TYPE_CHECKING:  #229 (line in Coconut source)
                        if _coconut_match_temp_155:  #229 (line in Coconut source)
                            if TYPE_CHECKING:  #229 (line in Coconut source)
                                _coconut_match_temp_159 = _coconut_match_temp_154  #229 (line in Coconut source)
                            else:  #229 (line in Coconut source)
                                _coconut_match_temp_159 = _coconut_tuple_getitem(_coconut_match_temp_154, _coconut_all_fields)  #229 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_159) >= 1:  #229 (line in Coconut source)
                                _coconut_match_temp_160 = (_coconut.len(_coconut_match_temp_159) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_154, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_159) <= _coconut.len(_coconut.getattr(_coconut_match_temp_154, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_154, "_coconut_data_defaults", {}) and _coconut_match_temp_159[i] == _coconut.getattr(_coconut_match_temp_154, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_154, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_154, "__match_args__") else _coconut.len(_coconut_match_temp_159) == 1  #229 (line in Coconut source)
                                if _coconut_match_temp_160:  #229 (line in Coconut source)
                                    _coconut_match_check_10 = True  #229 (line in Coconut source)

                    if not _coconut_match_check_10:  #229 (line in Coconut source)
                        if not _coconut_match_temp_155:  #229 (line in Coconut source)
                            if TYPE_CHECKING:  #229 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_154, Left)  #229 (line in Coconut source)
                                _coconut_match_temp_156 = _coconut_self_match(Left, _coconut_match_temp_154)  #229 (line in Coconut source)
                            else:  #229 (line in Coconut source)
                                _coconut_match_temp_156 = _coconut_self_match(Left, _coconut_match_temp_154)  #229 (line in Coconut source)
                            _coconut_match_check_10 = True  #229 (line in Coconut source)
                        if _coconut_match_check_10:  #229 (line in Coconut source)
                            _coconut_match_check_10 = False  #229 (line in Coconut source)
                            if not _coconut_match_check_10 and not TYPE_CHECKING:  #229 (line in Coconut source)
                                if _coconut_match_temp_156:  #229 (line in Coconut source)
                                    _coconut_match_check_10 = True  #229 (line in Coconut source)

                            if not _coconut_match_check_10:  #229 (line in Coconut source)
                                if not _coconut_match_temp_156:  #229 (line in Coconut source)
                                    _coconut_match_temp_161 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #229 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_161) is not _coconut.tuple:  #229 (line in Coconut source)
                                        raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #229 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_161) < 1:  #229 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_161),))  #229 (line in Coconut source)
                                    _coconut_match_temp_162 = _coconut.getattr(_coconut_match_temp_154, _coconut_match_temp_161[0], _coconut_sentinel)  #229 (line in Coconut source)
                                    if _coconut_match_temp_162 is not _coconut_sentinel:  #229 (line in Coconut source)
                                        _coconut_match_check_10 = True  #229 (line in Coconut source)




                if _coconut_match_check_10:  #229 (line in Coconut source)
                    if _coconut_match_set_name_other is not _coconut_sentinel:  #229 (line in Coconut source)
                        other = _coconut_match_set_name_other  #229 (line in Coconut source)

                if _coconut_match_check_10:  #229 (line in Coconut source)

                        return other  #229 (line in Coconut source)

            if not _coconut_match_check_10:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_sentinel  #230 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_sentinel  #230 (line in Coconut source)
                    _coconut_match_temp_165 = False  # type: _coconut.bool  #230 (line in Coconut source)
                    e = _coconut_sentinel  #230 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #230 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_163  #230 (line in Coconut source)
                    _coconut_match_temp_166 = Right  #230 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_163, _coconut_match_temp_166)):  #230 (line in Coconut source)
                        _coconut_match_temp_164 = _coconut.getattr(_coconut_match_temp_166, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_166, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_166)  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_10 = True  #230 (line in Coconut source)
                if _coconut_match_check_10:  #230 (line in Coconut source)
                    _coconut_match_check_10 = False  #230 (line in Coconut source)
                    if not _coconut_match_check_10 and not TYPE_CHECKING:  #230 (line in Coconut source)
                        if _coconut_match_temp_164:  #230 (line in Coconut source)
                            if TYPE_CHECKING:  #230 (line in Coconut source)
                                _coconut_match_temp_167 = _coconut_match_temp_163  #230 (line in Coconut source)
                            else:  #230 (line in Coconut source)
                                _coconut_match_temp_167 = _coconut_tuple_getitem(_coconut_match_temp_163, _coconut_all_fields)  #230 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_167) >= 1:  #230 (line in Coconut source)
                                _coconut_match_temp_168 = (_coconut.len(_coconut_match_temp_167) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_163, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_167) <= _coconut.len(_coconut.getattr(_coconut_match_temp_163, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_163, "_coconut_data_defaults", {}) and _coconut_match_temp_167[i] == _coconut.getattr(_coconut_match_temp_163, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_163, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_163, "__match_args__") else _coconut.len(_coconut_match_temp_167) == 1  #230 (line in Coconut source)
                                if _coconut_match_temp_168:  #230 (line in Coconut source)
                                    _coconut_match_check_10 = True  #230 (line in Coconut source)

                    if not _coconut_match_check_10:  #230 (line in Coconut source)
                        if not _coconut_match_temp_164:  #230 (line in Coconut source)
                            if TYPE_CHECKING:  #230 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_163, Right)  #230 (line in Coconut source)
                                _coconut_match_temp_165 = _coconut_self_match(Right, _coconut_match_temp_163)  #230 (line in Coconut source)
                            else:  #230 (line in Coconut source)
                                _coconut_match_temp_165 = _coconut_self_match(Right, _coconut_match_temp_163)  #230 (line in Coconut source)
                            _coconut_match_check_10 = True  #230 (line in Coconut source)
                        if _coconut_match_check_10:  #230 (line in Coconut source)
                            _coconut_match_check_10 = False  #230 (line in Coconut source)
                            if not _coconut_match_check_10 and not TYPE_CHECKING:  #230 (line in Coconut source)
                                if _coconut_match_temp_165:  #230 (line in Coconut source)
                                    _coconut_match_check_10 = True  #230 (line in Coconut source)

                            if not _coconut_match_check_10:  #230 (line in Coconut source)
                                if not _coconut_match_temp_165:  #230 (line in Coconut source)
                                    _coconut_match_temp_169 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #230 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_169) is not _coconut.tuple:  #230 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #230 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_169) < 1:  #230 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_169),))  #230 (line in Coconut source)
                                    _coconut_match_temp_170 = _coconut.getattr(_coconut_match_temp_163, _coconut_match_temp_169[0], _coconut_sentinel)  #230 (line in Coconut source)
                                    if _coconut_match_temp_170 is not _coconut_sentinel:  #230 (line in Coconut source)
                                        _coconut_match_check_10 = True  #230 (line in Coconut source)




                if _coconut_match_check_10:  #230 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #230 (line in Coconut source)
                        e = _coconut_match_set_name_e  #230 (line in Coconut source)

                if _coconut_match_check_10:  #230 (line in Coconut source)

                        return e  #230 (line in Coconut source)


            if _coconut_match_check_10 is False:  #227 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #227 (line in Coconut source)




    __alt__ = __mappend__  #232 (line in Coconut source)

    if TYPE_CHECKING:  #234 (line in Coconut source)
        @_coconut_tco  #234 (line in Coconut source)
        def __traverse__(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #234 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #234 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_10(self: Either[_coconut_typevar_L_0, _coconut_typevar_R_0], func: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #234 (line in Coconut source)
            if _coconut.isinstance(self, Right):  #234 (line in Coconut source)
                pass  #234 (line in Coconut source)
            elif _coconut.isinstance(self, Left):  #234 (line in Coconut source)
                pass  #234 (line in Coconut source)
            else:  #234 (line in Coconut source)
                _coconut.match_must_be_total(self)  #234 (line in Coconut source)

    else:  #234 (line in Coconut source)
        @_coconut_tco  #234 (line in Coconut source)
        @_coconut_mark_as_match  #235 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #234 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #234 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #234 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #234 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
            if not _coconut_match_check_11:  #236 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #236 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #236 (line in Coconut source)
                if TYPE_CHECKING:  #236 (line in Coconut source)
                    _coconut_match_temp_171 = _coconut_sentinel  #236 (line in Coconut source)
                    _coconut_match_temp_172 = _coconut_sentinel  #236 (line in Coconut source)
                    _coconut_match_temp_173 = False  # type: _coconut.bool  #236 (line in Coconut source)
                    func = _coconut_sentinel  #236 (line in Coconut source)
                    x = _coconut_sentinel  #236 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                    _coconut_match_temp_171 = _coconut_match_args[0]  #236 (line in Coconut source)
                    _coconut_match_temp_174 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #236 (line in Coconut source)
                    _coconut_match_temp_175 = Right  #236 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_174  #236 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_171, _coconut_match_temp_175)):  #236 (line in Coconut source)
                        _coconut_match_temp_172 = _coconut.getattr(_coconut_match_temp_175, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_175, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_175)  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_11 = True  #236 (line in Coconut source)
                if _coconut_match_check_11:  #236 (line in Coconut source)
                    _coconut_match_check_11 = False  #236 (line in Coconut source)
                    if not _coconut_match_check_11 and not TYPE_CHECKING:  #236 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
                        if _coconut_match_temp_172:  #236 (line in Coconut source)
                            if TYPE_CHECKING:  #236 (line in Coconut source)
                                _coconut_match_temp_176 = _coconut_match_temp_171  #236 (line in Coconut source)
                            else:  #236 (line in Coconut source)
                                _coconut_match_temp_176 = _coconut_tuple_getitem(_coconut_match_temp_171, _coconut_all_fields)  #236 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_176) >= 1:  #236 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_176[0]  #236 (line in Coconut source)
                                _coconut_match_temp_177 = (_coconut.len(_coconut_match_temp_176) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_171, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_176) <= _coconut.len(_coconut.getattr(_coconut_match_temp_171, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_171, "_coconut_data_defaults", {}) and _coconut_match_temp_176[i] == _coconut.getattr(_coconut_match_temp_171, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_171, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_171, "__match_args__") else _coconut.len(_coconut_match_temp_176) == 1  #236 (line in Coconut source)
                                if _coconut_match_temp_177:  #236 (line in Coconut source)
                                    _coconut_match_check_11 = True  #236 (line in Coconut source)
                        if _coconut_match_check_11:  #236 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #236 (line in Coconut source)
                                x = _coconut_match_set_name_x  #236 (line in Coconut source)

                    if not _coconut_match_check_11:  #236 (line in Coconut source)
                        if not _coconut_match_temp_172:  #236 (line in Coconut source)
                            if TYPE_CHECKING:  #236 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_171, Right)  #236 (line in Coconut source)
                                _coconut_match_temp_173 = _coconut_self_match(Right, _coconut_match_temp_171)  #236 (line in Coconut source)
                            else:  #236 (line in Coconut source)
                                _coconut_match_temp_173 = _coconut_self_match(Right, _coconut_match_temp_171)  #236 (line in Coconut source)
                            _coconut_match_check_11 = True  #236 (line in Coconut source)
                        if _coconut_match_check_11:  #236 (line in Coconut source)
                            _coconut_match_check_11 = False  #236 (line in Coconut source)
                            if not _coconut_match_check_11 and not TYPE_CHECKING:  #236 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
                                if _coconut_match_temp_173:  #236 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_171  #236 (line in Coconut source)
                                    _coconut_match_check_11 = True  #236 (line in Coconut source)
                                if _coconut_match_check_11:  #236 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #236 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #236 (line in Coconut source)

                            if not _coconut_match_check_11:  #236 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
                                if not _coconut_match_temp_173:  #236 (line in Coconut source)
                                    _coconut_match_temp_178 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #236 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_178) is not _coconut.tuple:  #236 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #236 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_178) < 1:  #236 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_178),))  #236 (line in Coconut source)
                                    _coconut_match_temp_179 = _coconut.getattr(_coconut_match_temp_171, _coconut_match_temp_178[0], _coconut_sentinel)  #236 (line in Coconut source)
                                    if _coconut_match_temp_179 is not _coconut_sentinel:  #236 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_179  #236 (line in Coconut source)
                                        _coconut_match_check_11 = True  #236 (line in Coconut source)
                                if _coconut_match_check_11:  #236 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #236 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #236 (line in Coconut source)




                if _coconut_match_check_11:  #236 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #236 (line in Coconut source)
                        func = _coconut_match_set_name_func  #236 (line in Coconut source)

                if _coconut_match_check_11:  #236 (line in Coconut source)

                        return fmap(Right, func(x))  #236 (line in Coconut source)

            if not _coconut_match_check_11:  #237 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #237 (line in Coconut source)
                if TYPE_CHECKING:  #237 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                    _coconut_match_temp_180 = _coconut_sentinel  #237 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_sentinel  #237 (line in Coconut source)
                    _coconut_match_temp_182 = False  # type: _coconut.bool  #237 (line in Coconut source)
                    e = _coconut_sentinel  #237 (line in Coconut source)
                if (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #237 (line in Coconut source)
                    _coconut_match_temp_180 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #237 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_180  #237 (line in Coconut source)
                    _coconut_match_temp_183 = Left  #237 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_180, _coconut_match_temp_183)):  #237 (line in Coconut source)
                        _coconut_match_temp_181 = _coconut.getattr(_coconut_match_temp_183, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_183, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_183)  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_11 = True  #237 (line in Coconut source)
                if _coconut_match_check_11:  #237 (line in Coconut source)
                    _coconut_match_check_11 = False  #237 (line in Coconut source)
                    if not _coconut_match_check_11 and not TYPE_CHECKING:  #237 (line in Coconut source)
                        if _coconut_match_temp_181:  #237 (line in Coconut source)
                            if TYPE_CHECKING:  #237 (line in Coconut source)
                                _coconut_match_temp_184 = _coconut_match_temp_180  #237 (line in Coconut source)
                            else:  #237 (line in Coconut source)
                                _coconut_match_temp_184 = _coconut_tuple_getitem(_coconut_match_temp_180, _coconut_all_fields)  #237 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_184) >= 1:  #237 (line in Coconut source)
                                _coconut_match_temp_185 = (_coconut.len(_coconut_match_temp_184) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_180, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_184) <= _coconut.len(_coconut.getattr(_coconut_match_temp_180, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_180, "_coconut_data_defaults", {}) and _coconut_match_temp_184[i] == _coconut.getattr(_coconut_match_temp_180, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_180, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_180, "__match_args__") else _coconut.len(_coconut_match_temp_184) == 1  #237 (line in Coconut source)
                                if _coconut_match_temp_185:  #237 (line in Coconut source)
                                    _coconut_match_check_11 = True  #237 (line in Coconut source)

                    if not _coconut_match_check_11:  #237 (line in Coconut source)
                        if not _coconut_match_temp_181:  #237 (line in Coconut source)
                            if TYPE_CHECKING:  #237 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_180, Left)  #237 (line in Coconut source)
                                _coconut_match_temp_182 = _coconut_self_match(Left, _coconut_match_temp_180)  #237 (line in Coconut source)
                            else:  #237 (line in Coconut source)
                                _coconut_match_temp_182 = _coconut_self_match(Left, _coconut_match_temp_180)  #237 (line in Coconut source)
                            _coconut_match_check_11 = True  #237 (line in Coconut source)
                        if _coconut_match_check_11:  #237 (line in Coconut source)
                            _coconut_match_check_11 = False  #237 (line in Coconut source)
                            if not _coconut_match_check_11 and not TYPE_CHECKING:  #237 (line in Coconut source)
                                if _coconut_match_temp_182:  #237 (line in Coconut source)
                                    _coconut_match_check_11 = True  #237 (line in Coconut source)

                            if not _coconut_match_check_11:  #237 (line in Coconut source)
                                if not _coconut_match_temp_182:  #237 (line in Coconut source)
                                    _coconut_match_temp_186 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #237 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_186) is not _coconut.tuple:  #237 (line in Coconut source)
                                        raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #237 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_186) < 1:  #237 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_186),))  #237 (line in Coconut source)
                                    _coconut_match_temp_187 = _coconut.getattr(_coconut_match_temp_180, _coconut_match_temp_186[0], _coconut_sentinel)  #237 (line in Coconut source)
                                    if _coconut_match_temp_187 is not _coconut_sentinel:  #237 (line in Coconut source)
                                        _coconut_match_check_11 = True  #237 (line in Coconut source)




                if _coconut_match_check_11:  #237 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #237 (line in Coconut source)
                        e = _coconut_match_set_name_e  #237 (line in Coconut source)

                if _coconut_match_check_11:  #237 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(e)  #237 (line in Coconut source)



            if _coconut_match_check_11 is False:  #234 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #234 (line in Coconut source)




_coconut_union_Either.__name__ = _coconut_union_Either.__qualname__ = _coconut_py_str('Either')  #197 (line in Coconut source)
if TYPE_CHECKING:  #203 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #203 (line in Coconut source)
        __match_args__ = ('x',)  #203 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_L_0') -> 'Left[_coconut_typevar_L_0, _coconut.typing.Any]':  #203 (line in Coconut source)
            raise _coconut.NotImplementedError()  #203 (line in Coconut source)
        @_coconut.property  #203 (line in Coconut source)
        def x(self) -> '_coconut_typevar_L_0':  #203 (line in Coconut source)
            raise _coconut.NotImplementedError()  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.NamedTuple("Left", [("x", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #203 (line in Coconut source)
        __slots__ = ()  #203 (line in Coconut source)
class Left(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Left[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('x',)  #203 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)

    def __bool__(self) -> bool:  #204 (line in Coconut source)
        return False  #204 (line in Coconut source)


    def __toList__(self) -> T.Tuple[()]:  #206 (line in Coconut source)
        return ()  #206 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #208 (line in Coconut source)
        __match_args__ = ('x',)  #208 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_R_0') -> 'Right[_coconut.typing.Any, _coconut_typevar_R_0]':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
        @_coconut.property  #208 (line in Coconut source)
        def x(self) -> '_coconut_typevar_R_0':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.NamedTuple("Right", [("x", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #208 (line in Coconut source)
        __slots__ = ()  #208 (line in Coconut source)
class Right(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Right[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('x',)  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    Either = _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]]  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    _coconut_union_Either.__union_variants__ = (Left, Right)  #197 (line in Coconut source)
    _coconut_union_Either.__union__ = _coconut_union_Either  #197 (line in Coconut source)
    Either = _coconut_union_Either  #197 (line in Coconut source)

deriving(Ord, "Read")(Either)  #240 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #243 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #243 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def either(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> _coconut_typevar_C_0:  #243 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #243 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #243 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_11(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> None:  #243 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #243 (line in Coconut source)
            pass  #243 (line in Coconut source)
        elif _coconut.isinstance(e, Right):  #243 (line in Coconut source)
            pass  #243 (line in Coconut source)
        else:  #243 (line in Coconut source)
            _coconut.match_must_be_total(e)  #243 (line in Coconut source)

else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_mark_as_match  #246 (line in Coconut source)
    def either(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #243 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #243 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #243 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #243 (line in Coconut source)
        if TYPE_CHECKING:  #243 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #243 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #243 (line in Coconut source)
        if not _coconut_match_check_12:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #248 (line in Coconut source)
            _coconut_match_set_name_left_func = _coconut_sentinel  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_sentinel  #248 (line in Coconut source)
                _coconut_match_temp_189 = _coconut_sentinel  #248 (line in Coconut source)
                left_func = _coconut_sentinel  #248 (line in Coconut source)
                x = _coconut_sentinel  #248 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("left_func" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left_func")  #248 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_match_args[2]  #248 (line in Coconut source)
                _coconut_match_set_name_left_func = _coconut_match_temp_190  #248 (line in Coconut source)
                _coconut_match_temp_191 = Left  #248 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_188, _coconut_match_temp_191)):  #248 (line in Coconut source)
                    _coconut_match_temp_189 = _coconut.getattr(_coconut_match_temp_191, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_191, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_191)  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_12 = True  #248 (line in Coconut source)
            if _coconut_match_check_12:  #248 (line in Coconut source)
                _coconut_match_check_12 = False  #248 (line in Coconut source)
                if not _coconut_match_check_12:  #248 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #248 (line in Coconut source)
                    if _coconut_match_temp_189:  #248 (line in Coconut source)
                        if TYPE_CHECKING:  #248 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_188, Left)  #248 (line in Coconut source)
                            _coconut_match_temp_192 = _coconut_match_temp_188  #248 (line in Coconut source)
                        else:  #248 (line in Coconut source)
                            _coconut_match_temp_192 = _coconut_tuple_getitem(_coconut_match_temp_188, _coconut_all_fields)  #248 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_192) >= 1:  #248 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_192[0]  #248 (line in Coconut source)
                            _coconut_match_temp_193 = (_coconut.len(_coconut_match_temp_192) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_188, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_192) <= _coconut.len(_coconut.getattr(_coconut_match_temp_188, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_188, "_coconut_data_defaults", {}) and _coconut_match_temp_192[i] == _coconut.getattr(_coconut_match_temp_188, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_188, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_188, "__match_args__") else _coconut.len(_coconut_match_temp_192) == 1  #248 (line in Coconut source)
                            if _coconut_match_temp_193:  #248 (line in Coconut source)
                                _coconut_match_check_12 = True  #248 (line in Coconut source)
                    if _coconut_match_check_12:  #248 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #248 (line in Coconut source)
                            x = _coconut_match_set_name_x  #248 (line in Coconut source)

                if not _coconut_match_check_12 and not TYPE_CHECKING:  #248 (line in Coconut source)
                    if not _coconut_match_temp_189:  #248 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_self_match(Left, _coconut_match_temp_188)  #248 (line in Coconut source)
                        _coconut_match_check_12 = True  #248 (line in Coconut source)
                    if _coconut_match_check_12:  #248 (line in Coconut source)
                        _coconut_match_check_12 = False  #248 (line in Coconut source)
                        if not _coconut_match_check_12 and not TYPE_CHECKING:  #248 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #248 (line in Coconut source)
                            if _coconut_match_temp_194:  #248 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_188  #248 (line in Coconut source)
                                _coconut_match_check_12 = True  #248 (line in Coconut source)
                            if _coconut_match_check_12:  #248 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #248 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #248 (line in Coconut source)

                        if not _coconut_match_check_12:  #248 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #248 (line in Coconut source)
                            if not _coconut_match_temp_194:  #248 (line in Coconut source)
                                _coconut_match_temp_195 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #248 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_195) is not _coconut.tuple:  #248 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #248 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_195) < 1:  #248 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_195),))  #248 (line in Coconut source)
                                _coconut_match_temp_196 = _coconut.getattr(_coconut_match_temp_188, _coconut_match_temp_195[0], _coconut_sentinel)  #248 (line in Coconut source)
                                if _coconut_match_temp_196 is not _coconut_sentinel:  #248 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_196  #248 (line in Coconut source)
                                    _coconut_match_check_12 = True  #248 (line in Coconut source)
                            if _coconut_match_check_12:  #248 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #248 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #248 (line in Coconut source)




            if _coconut_match_check_12:  #248 (line in Coconut source)
                if _coconut_match_set_name_left_func is not _coconut_sentinel:  #248 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #248 (line in Coconut source)

            if _coconut_match_check_12:  #248 (line in Coconut source)

                    return _coconut_tail_call_of(left_func)(x)  #248 (line in Coconut source)

        if not _coconut_match_check_12:  #249 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("right_func" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Right)):  #249 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #249 (line in Coconut source)
                _coconut_match_set_name_right_func = _coconut_sentinel  #249 (line in Coconut source)
                if TYPE_CHECKING:  #249 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
                    _coconut_match_temp_197 = _coconut_sentinel  #249 (line in Coconut source)
                    _coconut_match_temp_198 = _coconut_sentinel  #249 (line in Coconut source)
                    right_func = _coconut_sentinel  #249 (line in Coconut source)
                    x = _coconut_sentinel  #249 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("right_func" not in _coconut_match_kwargs):  #249 (line in Coconut source)
                    _coconut_match_temp_199 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right_func")  #249 (line in Coconut source)
                    _coconut_match_temp_197 = _coconut_match_args[2]  #249 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_match_temp_199  #249 (line in Coconut source)
                    _coconut_match_temp_200 = Right  #249 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_197, _coconut_match_temp_200)):  #249 (line in Coconut source)
                        _coconut_match_temp_198 = _coconut.getattr(_coconut_match_temp_200, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_200, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_200)  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_12 = True  #249 (line in Coconut source)
                if _coconut_match_check_12:  #249 (line in Coconut source)
                    _coconut_match_check_12 = False  #249 (line in Coconut source)
                    if not _coconut_match_check_12:  #249 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #249 (line in Coconut source)
                        if _coconut_match_temp_198:  #249 (line in Coconut source)
                            if TYPE_CHECKING:  #249 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_197, Right)  #249 (line in Coconut source)
                                _coconut_match_temp_201 = _coconut_match_temp_197  #249 (line in Coconut source)
                            else:  #249 (line in Coconut source)
                                _coconut_match_temp_201 = _coconut_tuple_getitem(_coconut_match_temp_197, _coconut_all_fields)  #249 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_201) >= 1:  #249 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_201[0]  #249 (line in Coconut source)
                                _coconut_match_temp_202 = (_coconut.len(_coconut_match_temp_201) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_197, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_201) <= _coconut.len(_coconut.getattr(_coconut_match_temp_197, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_197, "_coconut_data_defaults", {}) and _coconut_match_temp_201[i] == _coconut.getattr(_coconut_match_temp_197, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_197, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_197, "__match_args__") else _coconut.len(_coconut_match_temp_201) == 1  #249 (line in Coconut source)
                                if _coconut_match_temp_202:  #249 (line in Coconut source)
                                    _coconut_match_check_12 = True  #249 (line in Coconut source)
                        if _coconut_match_check_12:  #249 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #249 (line in Coconut source)
                                x = _coconut_match_set_name_x  #249 (line in Coconut source)

                    if not _coconut_match_check_12 and not TYPE_CHECKING:  #249 (line in Coconut source)
                        if not _coconut_match_temp_198:  #249 (line in Coconut source)
                            _coconut_match_temp_203 = _coconut_self_match(Right, _coconut_match_temp_197)  #249 (line in Coconut source)
                            _coconut_match_check_12 = True  #249 (line in Coconut source)
                        if _coconut_match_check_12:  #249 (line in Coconut source)
                            _coconut_match_check_12 = False  #249 (line in Coconut source)
                            if not _coconut_match_check_12 and not TYPE_CHECKING:  #249 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #249 (line in Coconut source)
                                if _coconut_match_temp_203:  #249 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_197  #249 (line in Coconut source)
                                    _coconut_match_check_12 = True  #249 (line in Coconut source)
                                if _coconut_match_check_12:  #249 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #249 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #249 (line in Coconut source)

                            if not _coconut_match_check_12:  #249 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #249 (line in Coconut source)
                                if not _coconut_match_temp_203:  #249 (line in Coconut source)
                                    _coconut_match_temp_204 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #249 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_204) is not _coconut.tuple:  #249 (line in Coconut source)
                                        raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #249 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_204) < 1:  #249 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_204),))  #249 (line in Coconut source)
                                    _coconut_match_temp_205 = _coconut.getattr(_coconut_match_temp_197, _coconut_match_temp_204[0], _coconut_sentinel)  #249 (line in Coconut source)
                                    if _coconut_match_temp_205 is not _coconut_sentinel:  #249 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_205  #249 (line in Coconut source)
                                        _coconut_match_check_12 = True  #249 (line in Coconut source)
                                if _coconut_match_check_12:  #249 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #249 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #249 (line in Coconut source)




                if _coconut_match_check_12:  #249 (line in Coconut source)
                    if _coconut_match_set_name_right_func is not _coconut_sentinel:  #249 (line in Coconut source)
                        right_func = _coconut_match_set_name_right_func  #249 (line in Coconut source)

            if _coconut_match_check_12:  #249 (line in Coconut source)

                    return _coconut_tail_call_of(right_func)(x)  #249 (line in Coconut source)


# Char and String:


        if _coconut_match_check_12 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def either[A, B, C]:', _coconut_match_args)  #243 (line in Coconut source)




Char = str  #254 (line in Coconut source)
String = str  #255 (line in Coconut source)


# Tuples:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #261 (line in Coconut source)

def fst(pair: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])) -> _coconut_typevar_A_6:  #261 (line in Coconut source)
    """
    fst :: (a, b) -> a
    """  #264 (line in Coconut source)
    return pair[0]  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst)  #261 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #268 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #268 (line in Coconut source)

def snd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7])) -> _coconut_typevar_B_7:  #268 (line in Coconut source)
    """
    snd :: (a, b) -> b
    """  #271 (line in Coconut source)
    return pair[1]  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd)  #268 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #275 (line in Coconut source)

def curry(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])], _coconut_typevar_C_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_8], _coconut_typevar_C_1]:  #275 (line in Coconut source)
    """
    curry :: ((a, b) -> c) -> a -> b -> c
    -- curry a function of a pair into a function of two arguments
    --  (see also curried to curry a Python function Haskell-style)
    """  #280 (line in Coconut source)
    return lambda x, y: func((x, y))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry)  #275 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #284 (line in Coconut source)

def uncurry(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_9], _coconut_typevar_C_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], _coconut_typevar_C_2]:  #284 (line in Coconut source)
    """
    uncurry :: (a -> b -> c) -> (a, b) -> c
    -- uncurry a function of two arguments into a function of a pair
    --  (see also uncurried to uncurry a Haskell-style function)
    """  #289 (line in Coconut source)
    return lambda pair: (func)(*pair)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry)  #284 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #293 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #293 (line in Coconut source)

def swap(pair: (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_10])) -> (_coconut.typing.Tuple[_coconut_typevar_B_10, _coconut_typevar_A_10]):  #293 (line in Coconut source)
    """
    import Data.Tuple
    swap :: (a, b) -> (b, a)
    """  #297 (line in Coconut source)
    return (pair[1], pair[0])  #298 (line in Coconut source)


# Miscellaneous functions:


#: id :: a -> a
#: -- Coconut's ident
if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #293 (line in Coconut source)


id = ident  #306 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #309 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #309 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #309 (line in Coconut source)

def dot(f: _coconut.typing.Callable[[_coconut_typevar_B_11], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_11]) -> _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_C_3]:  #309 (line in Coconut source)
    """
    dot :: (b -> c) -> (a -> b) -> a -> c
    dot = (.)
    -- Coconut's f .. g
    """  #314 (line in Coconut source)
    return _coconut_forward_compose(g, f)  #315 (line in Coconut source)


#: apply :: (a -> b) -> a -> b
#: apply = ($)
#: -- Coconut's call; see of for application that curries like Haskell's
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #309 (line in Coconut source)


apply = call  #321 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def until(cond: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_A_12], x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #324 (line in Coconut source)
    """
    until :: (a -> Bool) -> (a -> a) -> a -> a
    """  #327 (line in Coconut source)
    while True:  #324 (line in Coconut source)
        if cond(x):  #328 (line in Coconut source)
            return x  #329 (line in Coconut source)
        try:  #330 (line in Coconut source)
            _coconut_tre_check_0 = until is _coconut_recursive_func_0  #330 (line in Coconut source)
        except _coconut.NameError:  #330 (line in Coconut source)
            _coconut_tre_check_0 = False  #330 (line in Coconut source)
        if _coconut_tre_check_0:  #330 (line in Coconut source)
            (cond, func, x,) = (cond, func, func(x),)  #330 (line in Coconut source)
            continue  #330 (line in Coconut source)
        else:  #330 (line in Coconut source)
            return _coconut_tail_call_of(until)(cond, func, func(x))  #330 (line in Coconut source)
        return None  #324 (line in Coconut source)


_coconut_recursive_func_0 = until  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #324 (line in Coconut source)


class ErrorCall(Exception):  #333 (line in Coconut source)
    """
    The exception raised by error and undefined.
    """  #336 (line in Coconut source)


class NonTermination(Exception):  #339 (line in Coconut source)
    """
    The exception raised when a value depends on itself (GHC's <<loop>>),
    as when mfix's knot is forced too early.
    """  #343 (line in Coconut source)
    def __str__(self) -> str:  #344 (line in Coconut source)
        return "<<loop>>"  #344 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #344 (line in Coconut source)

class FixIOException(Exception):  #347 (line in Coconut source)
    """
    The exception raised when fixIO's result is used before the action
    finishes.
    """  #351 (line in Coconut source)
    def __str__(self) -> str:  #352 (line in Coconut source)
        return "cyclic evaluation in fixIO"  #352 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #352 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #366 (line in Coconut source)
class _Knot():  #355 (line in Coconut source)
    """
    A thunk for a value that's still being computed: mfix passes one to
    its function and ties it to the result, and forcing it before then
    raises the exception it was made with.
    """  #360 (line in Coconut source)
    __slots__ = ("_value", "_exc")  #361 (line in Coconut source)

    def __init__(self, exc: type=NonTermination) -> None:  #363 (line in Coconut source)
        self._exc = exc  # NOQA (a knot is tied once, after it's made)  #364 (line in Coconut source)


    def tie(self, value: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #366 (line in Coconut source)
        self._value = value  # NOQA (a knot is tied once, after it's made)  #367 (line in Coconut source)
        return value  #368 (line in Coconut source)


    def __call__(self) -> T.Any:  #370 (line in Coconut source)
        if not (hasattr)(self, "_value"):  #371 (line in Coconut source)
            raise self._exc()  #372 (line in Coconut source)
        return self._value  #373 (line in Coconut source)


    def __repr__(self) -> str:  #375 (line in Coconut source)
        return "<knot>"  #375 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #375 (line in Coconut source)

def error(msg: str) -> T.NoReturn:  #378 (line in Coconut source)
    """
    error :: [Char] -> a
    """  #381 (line in Coconut source)
    raise ErrorCall(msg)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #378 (line in Coconut source)


def errorWithoutStackTrace(msg: str) -> T.NoReturn:  #385 (line in Coconut source)
    """
    errorWithoutStackTrace :: [Char] -> a
    """  #388 (line in Coconut source)
    raise ErrorCall(msg) from None  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithoutStackTrace)  #385 (line in Coconut source)


class _Undefined():  #392 (line in Coconut source)
    """
    undefined :: a
    -- undefined raises ErrorCall whenever it is used
    """  #396 (line in Coconut source)
    __slots__ = ()  #397 (line in Coconut source)

    def __repr__(self) -> str:  #399 (line in Coconut source)
        return "undefined"  #399 (line in Coconut source)


    def _raise(self, *args: T.Any, **kwargs: T.Any) -> T.NoReturn:  #401 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #402 (line in Coconut source)


    __call__ = __bool__ = __eq__ = __hash__ = __iter__ = __len__ = __getitem__ = _raise  #404 (line in Coconut source)

    def __getattr__(self, name: str) -> T.NoReturn:  #406 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #407 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #407 (line in Coconut source)

undefined: T.Any = _Undefined()  #410 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #410 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #413 (line in Coconut source)

def seq(x: object, y: _coconut_typevar_B_12) -> _coconut_typevar_B_12:  #413 (line in Coconut source)
    """
    seq :: a -> b -> b
    -- seq doesn't need to do anything, since Python is already strict
    """  #417 (line in Coconut source)
    return y  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #413 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #421 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #421 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def cbv(func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13], arg: _coconut_typevar_A_14) -> _coconut_typevar_B_13:  #421 (line in Coconut source)
    """
    cbv :: (a -> b) -> a -> b
    cbv = ($!)
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(func)(arg)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbv)  #421 (line in Coconut source)


__all__ = ["Unit", "Bool", "not_", "otherwise", "Eq", "Ord", "Ordering", "LT", "EQ", "GT", "lt", "eq", "gt", "compare", "max", "min", "Maybe", "Nothing", "Just", "nothing", "maybe", "Either", "Left", "Right", "either", "Char", "String", "fst", "snd", "curry", "uncurry", "swap", "id", "dot", "apply", "until", "ErrorCall", "NonTermination", "FixIOException", "error", "errorWithoutStackTrace", "undefined", "seq", "cbv"]  #429 (line in Coconut source)
