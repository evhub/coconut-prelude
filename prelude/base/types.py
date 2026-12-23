#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe10c03d4

# Compiled with Coconut version 3.4.0-post_dev24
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
_coconut_header_info = ('3.4.0-post_dev24', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import builtins as _builtins  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import bot  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import Polymorphic  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.util import deriving  #18 (line in Coconut source)
from prelude.util import or_builtin  #18 (line in Coconut source)


#: Haskell's (), whose only value is ()
if TYPE_CHECKING:  #22 (line in Coconut source)
    Unit: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[()])'  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Unit = _coconut_type_alias('Unit', '(_coconut.typing.Tuple[()])', _coconut.globals())  #22 (line in Coconut source)



# Bool:

Bool = bool  #27 (line in Coconut source)


def not_(x: bool) -> bool:  #30 (line in Coconut source)
    """
    not_ :: Bool -> Bool
    not_ = not
    """  #34 (line in Coconut source)
    return not x  #35 (line in Coconut source)


#: otherwise :: Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #30 (line in Coconut source)


otherwise: bool = True  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


# Eq and Ord:


class Eq(T.Protocol):  #45 (line in Coconut source)
    """
    class Eq a where
        (==), (/=) :: a -> a -> Bool
    -- Eq is just Python's __eq__ and __ne__
    """  #50 (line in Coconut source)
    def __eq__(self, other: T.Any, /) -> bool:  #51 (line in Coconut source)
        return bot  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)

class Ord(Eq, T.Protocol):  #54 (line in Coconut source)
    """
    class Eq a => Ord a where
        compare :: a -> a -> Ordering
        (<), (<=), (>), (>=) :: a -> a -> Bool
        max, min :: a -> a -> a
    -- Ord is just Python's __lt__, __le__, __gt__, and __ge__
    """  #61 (line in Coconut source)
    def __lt__(self, other: T.Any, /) -> bool:  #62 (line in Coconut source)
        return bot  #62 (line in Coconut source)

    def __le__(self, other: T.Any, /) -> bool:  #63 (line in Coconut source)
        return bot  #63 (line in Coconut source)

    def __gt__(self, other: T.Any, /) -> bool:  #64 (line in Coconut source)
        return bot  #64 (line in Coconut source)

    def __ge__(self, other: T.Any, /) -> bool:  #65 (line in Coconut source)
        return bot  #65 (line in Coconut source)


# Ordering:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)

class _coconut_union_Ordering(_coconut.union_base):  #71 (line in Coconut source)
    """
    data Ordering = LT | EQ | GT
        deriving (Eq, Ord, Enum, Bounded, Show, Read)
    -- the canonical instances are lt, eq, and gt
    """  #76 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    if TYPE_CHECKING:  #71 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LT], _coconut.typing.Type[EQ], _coconut.typing.Type[GT]], ...]]'  #71 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Ordering]]'  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        _coconut_union_variants = ('LT', 'EQ', 'GT')  #71 (line in Coconut source)

    @staticmethod  #87 (line in Coconut source)
    def __mempty__() -> Ordering:  #88 (line in Coconut source)
        return EQ()  #88 (line in Coconut source)


    if TYPE_CHECKING:  #90 (line in Coconut source)
        def __mappend__(self: Ordering, other: Ordering) -> Ordering:  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #90 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Ordering, other: Ordering) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(EQ, 0)[0] or EQ) or _coconut.isinstance(self, _coconut.unhandled_data_type(LT, 0)[0] or LT) or _coconut.isinstance(self, _coconut.unhandled_data_type(GT, 0)[0] or GT):  #90 (line in Coconut source)
                pass  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(self)  #90 (line in Coconut source)

    else:  #90 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Ordering', "return": 'Ordering'}, classdict=_coconut.locals())  #90 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #90 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #90 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
            if not _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                if TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #92 (line in Coconut source)
                    other = _coconut_sentinel  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, EQ):  #92 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, EQ, 'EQ', 0)  # type: _coconut.matched_fields  #92 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #92 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    other = _coconut_match_set_name_other  #92 (line in Coconut source)

                    return other  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
                if TYPE_CHECKING:  #93 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_sentinel  #93 (line in Coconut source)
                    o = _coconut_sentinel  #93 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("o" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_match_args[0]  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    _coconut_match_check_0 = False  #93 (line in Coconut source)
                    if not _coconut_match_check_0:  #93 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #93 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, LT):  #93 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, LT, 'LT', 0)  # type: _coconut.matched_fields  #93 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)

                    if not _coconut_match_check_0:  #93 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #93 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, GT):  #93 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, GT, 'GT', 0)  # type: _coconut.matched_fields  #93 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)


                if _coconut_match_check_0:  #93 (line in Coconut source)
                    o = _coconut_match_set_name_o  #93 (line in Coconut source)

                    return o  #93 (line in Coconut source)



            if _coconut_match_check_0 is False:  #90 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #90 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #71 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Ordering'))(_coconut_union_Ordering)  #71 (line in Coconut source)
class LT(_coconut_union_Ordering, _coconut.collections.namedtuple("LT", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

    def __bool__(self) -> bool:  #79 (line in Coconut source)
        return True  #79 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

class EQ(_coconut_union_Ordering, _coconut.collections.namedtuple("EQ", ()), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ()  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)


class GT(_coconut_union_Ordering, _coconut.collections.namedtuple("GT", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

    def __bool__(self) -> bool:  #84 (line in Coconut source)
        return True  #84 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

if TYPE_CHECKING:  #71 (line in Coconut source)
    Ordering = LT | EQ | GT  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    _coconut_union_Ordering.__union_variants__ = (LT, EQ, GT)  #71 (line in Coconut source)
    _coconut_union_Ordering.__union__ = _coconut_union_Ordering  #71 (line in Coconut source)
    Ordering = _coconut_union_Ordering  #71 (line in Coconut source)

deriving(Ord, "Enum", "Bounded", "Read")(Ordering)  #96 (line in Coconut source)

lt: Ordering = LT()  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
eq: Ordering = EQ()  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
gt: Ordering = GT()  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='Ord', infer_variance=True)  #103 (line in Coconut source)
    def compare(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> Ordering:  #103 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #103 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"return": 'Ordering'})  #103 (line in Coconut source)
    def compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #103 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #103 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #108 (line in Coconut source)
                x = _coconut_sentinel  #108 (line in Coconut source)
                y = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                y = _coconut_match_set_name_y  #108 (line in Coconut source)
                if x == y:  #108 (line in Coconut source)

                    return eq  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_1 = False  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #109 (line in Coconut source)
                x = _coconut_sentinel  #109 (line in Coconut source)
                y = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                y = _coconut_match_set_name_y  #109 (line in Coconut source)
                if x < y:  #109 (line in Coconut source)

                    return lt  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_1 = False  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)

                return gt  #110 (line in Coconut source)



        if _coconut_match_check_1 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compare[A <: Ord]:', _coconut_match_args)  #103 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", bound='Ord', infer_variance=True)  #113 (line in Coconut source)

@or_builtin(_builtins.max)  #113 (line in Coconut source)
def max(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #114 (line in Coconut source)
    """
    max :: Ord a => a -> a -> a
    -- given anything but two arguments, this is Python's max (see maximum
    --  for the maximum of a Foldable)
    """  #119 (line in Coconut source)
    return y if x <= y else x  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max)  #113 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='Ord', infer_variance=True)  #123 (line in Coconut source)

@or_builtin(_builtins.min)  #123 (line in Coconut source)
def min(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #124 (line in Coconut source)
    """
    min :: Ord a => a -> a -> a
    -- given anything but two arguments, this is Python's min (see minimum
    --  for the minimum of a Foldable)
    """  #129 (line in Coconut source)
    return x if x <= y else y  #130 (line in Coconut source)


# Maybe:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min)  #123 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #163 (line in Coconut source)
class _coconut_union_Maybe(_coconut.union_base, Monadic[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #136 (line in Coconut source)
    """
    data Maybe a = Nothing | Just a
        deriving (Eq, Ord, Show, Read)
    -- the canonical instance of Nothing is nothing
    """  #141 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]], ...]]'  #136 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]]]'  #136 (line in Coconut source)
    else:  #136 (line in Coconut source)
        _coconut_union_variants = ('Nothing', 'Just')  #136 (line in Coconut source)

    @staticmethod  #146 (line in Coconut source)
    def __pure__(x: T.Any) -> Maybe[T.Any]:  #147 (line in Coconut source)
        return Just(x)  #147 (line in Coconut source)


    @staticmethod  #149 (line in Coconut source)
    def __fail__(msg: str) -> Maybe[T.Any]:  #150 (line in Coconut source)
        return Nothing()  #150 (line in Coconut source)


    @staticmethod  #152 (line in Coconut source)
    def __mempty__() -> Maybe[T.Any]:  #153 (line in Coconut source)
        return Nothing()  #153 (line in Coconut source)


    @staticmethod  #155 (line in Coconut source)
    def __empty__() -> Maybe[T.Any]:  #156 (line in Coconut source)
        return Nothing()  #156 (line in Coconut source)


    if TYPE_CHECKING:  #158 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> Maybe[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #158 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #158 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(self, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #158 (line in Coconut source)
                pass  #158 (line in Coconut source)
            else:  #158 (line in Coconut source)
                _coconut.match_must_be_total(self)  #158 (line in Coconut source)

    else:  #158 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #158 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #158 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #158 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #158 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
            if not _coconut_match_check_2:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #160 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #160 (line in Coconut source)
                    x = _coconut_sentinel  #160 (line in Coconut source)
                    func = _coconut_sentinel  #160 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #160 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Just):  #160 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut.matched_fields  #160 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_12  #160 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #160 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #160 (line in Coconut source)
                            if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                _coconut_match_check_2 = True  #160 (line in Coconut source)
                if _coconut_match_check_2:  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  #160 (line in Coconut source)
                    func = _coconut_match_set_name_func  #160 (line in Coconut source)

                    return Just(func(x))  #160 (line in Coconut source)

            if not _coconut_match_check_2:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                if _coconut_match_args_len == 2:  #161 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Nothing):  #161 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #161 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_2 = True  #161 (line in Coconut source)
                if _coconut_match_check_2:  #161 (line in Coconut source)

                    return Nothing()  #161 (line in Coconut source)


            if _coconut_match_check_2 is False:  #158 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #158 (line in Coconut source)




    if TYPE_CHECKING:  #163 (line in Coconut source)
        @_coconut_tco  #163 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> Maybe[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #163 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #163 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(self, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #163 (line in Coconut source)
                pass  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                _coconut.match_must_be_total(self)  #163 (line in Coconut source)

    else:  #163 (line in Coconut source)
        @_coconut_tco  #163 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #164 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #163 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #163 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #163 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #163 (line in Coconut source)
            if not _coconut_match_check_3:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #165 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #165 (line in Coconut source)
                    x = _coconut_sentinel  #165 (line in Coconut source)
                    func = _coconut_sentinel  #165 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #165 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #165 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Just):  #165 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  # type: _coconut.matched_fields  #165 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_17  #165 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #165 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #165 (line in Coconut source)
                            if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                _coconut_match_check_3 = True  #165 (line in Coconut source)
                if _coconut_match_check_3:  #165 (line in Coconut source)
                    x = _coconut_match_set_name_x  #165 (line in Coconut source)
                    func = _coconut_match_set_name_func  #165 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #165 (line in Coconut source)

            if not _coconut_match_check_3:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                if _coconut_match_args_len == 2:  #166 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Nothing):  #166 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #166 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #166 (line in Coconut source)
                            if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                _coconut_match_check_3 = True  #166 (line in Coconut source)
                if _coconut_match_check_3:  #166 (line in Coconut source)

                    return Nothing()  #166 (line in Coconut source)


            if _coconut_match_check_3 is False:  #163 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args)  #163 (line in Coconut source)




    if TYPE_CHECKING:  #168 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #168 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #168 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_3(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #168 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(self, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #168 (line in Coconut source)
                pass  #168 (line in Coconut source)
            else:  #168 (line in Coconut source)
                _coconut.match_must_be_total(self)  #168 (line in Coconut source)

    else:  #168 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Maybe[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #168 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #168 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #168 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #168 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
            if not _coconut_match_check_4:  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #170 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #170 (line in Coconut source)
                    x = _coconut_sentinel  #170 (line in Coconut source)
                    y = _coconut_sentinel  #170 (line in Coconut source)
                if _coconut_match_args_len == 2:  #170 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #170 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #170 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_21, Just)) and (_coconut.isinstance(_coconut_match_temp_22, Just)):  #170 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  # type: _coconut.matched_fields  #170 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  # type: _coconut.matched_fields  #170 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #170 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #170 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_24[0]  #170 (line in Coconut source)
                            if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                _coconut_match_check_4 = True  #170 (line in Coconut source)
                if _coconut_match_check_4:  #170 (line in Coconut source)
                    x = _coconut_match_set_name_x  #170 (line in Coconut source)
                    y = _coconut_match_set_name_y  #170 (line in Coconut source)

                    return Just(mappend(x, y))  #170 (line in Coconut source)

            if not _coconut_match_check_4:  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #171 (line in Coconut source)
                    m = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #171 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Just):  #171 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut.matched_fields  #171 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_4 = True  #171 (line in Coconut source)
                if _coconut_match_check_4:  #171 (line in Coconut source)
                    m = _coconut_match_set_name_m  #171 (line in Coconut source)

                    return m  #171 (line in Coconut source)

            if not _coconut_match_check_4:  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #172 (line in Coconut source)
                    other = _coconut_sentinel  #172 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #172 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #172 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Nothing):  #172 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #172 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_28  #172 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_4 = True  #172 (line in Coconut source)
                if _coconut_match_check_4:  #172 (line in Coconut source)
                    other = _coconut_match_set_name_other  #172 (line in Coconut source)

                    return other  #172 (line in Coconut source)


            if _coconut_match_check_4 is False:  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #168 (line in Coconut source)




    if TYPE_CHECKING:  #174 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]) -> _coconut.typing.Sequence[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_4(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(self, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #174 (line in Coconut source)
                pass  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(self)  #174 (line in Coconut source)

    else:  #174 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #174 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #174 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #174 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #174 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
            if not _coconut_match_check_5:  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
                    x = _coconut_sentinel  #176 (line in Coconut source)
                if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Just):  #176 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut.matched_fields  #176 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #176 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_5 = True  #176 (line in Coconut source)
                if _coconut_match_check_5:  #176 (line in Coconut source)
                    x = _coconut_match_set_name_x  #176 (line in Coconut source)

                    return [x,]  #176 (line in Coconut source)

            if not _coconut_match_check_5:  #177 (line in Coconut source)
                if TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Nothing):  #177 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #177 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_5 = True  #177 (line in Coconut source)
                if _coconut_match_check_5:  #177 (line in Coconut source)

                    return []  #177 (line in Coconut source)


            if _coconut_match_check_5 is False:  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__:', _coconut_match_args)  #174 (line in Coconut source)




    if TYPE_CHECKING:  #179 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #179 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_5(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(self, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #179 (line in Coconut source)
                pass  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                _coconut.match_must_be_total(self)  #179 (line in Coconut source)

    else:  #179 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Maybe[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #179 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #179 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #179 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #179 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
            if not _coconut_match_check_6:  #181 (line in Coconut source)
                if TYPE_CHECKING:  #181 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #181 (line in Coconut source)
                    m = _coconut_sentinel  #181 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #181 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, Just):  #181 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut.matched_fields  #181 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_6 = True  #181 (line in Coconut source)
                if _coconut_match_check_6:  #181 (line in Coconut source)
                    m = _coconut_match_set_name_m  #181 (line in Coconut source)

                    return m  #181 (line in Coconut source)

            if not _coconut_match_check_6:  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #182 (line in Coconut source)
                    other = _coconut_sentinel  #182 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #182 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, Nothing):  #182 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #182 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_37  #182 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #182 (line in Coconut source)
                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                _coconut_match_check_6 = True  #182 (line in Coconut source)
                if _coconut_match_check_6:  #182 (line in Coconut source)
                    other = _coconut_match_set_name_other  #182 (line in Coconut source)

                    return other  #182 (line in Coconut source)


            if _coconut_match_check_6 is False:  #179 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__:', _coconut_match_args)  #179 (line in Coconut source)




    if TYPE_CHECKING:  #184 (line in Coconut source)
        @_coconut_tco  #184 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #184 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #184 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_6(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #184 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(self, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #184 (line in Coconut source)
                pass  #184 (line in Coconut source)
            else:  #184 (line in Coconut source)
                _coconut.match_must_be_total(self)  #184 (line in Coconut source)

    else:  #184 (line in Coconut source)
        @_coconut_tco  #184 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #185 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #184 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #184 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #184 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
            if not _coconut_match_check_7:  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
                if TYPE_CHECKING:  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #186 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #186 (line in Coconut source)
                    x = _coconut_sentinel  #186 (line in Coconut source)
                    func = _coconut_sentinel  #186 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #186 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #186 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, Just):  #186 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut.matched_fields  #186 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_40  #186 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #186 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_41[0]  #186 (line in Coconut source)
                            if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                _coconut_match_check_7 = True  #186 (line in Coconut source)
                if _coconut_match_check_7:  #186 (line in Coconut source)
                    x = _coconut_match_set_name_x  #186 (line in Coconut source)
                    func = _coconut_match_set_name_func  #186 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Just, func(x))  #186 (line in Coconut source)

            if not _coconut_match_check_7:  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
                if TYPE_CHECKING:  #187 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #187 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #187 (line in Coconut source)
                    m = _coconut_sentinel  #187 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #187 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Nothing):  #187 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_7 = True  #187 (line in Coconut source)
                if _coconut_match_check_7:  #187 (line in Coconut source)
                    m = _coconut_match_set_name_m  #187 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(m)  #187 (line in Coconut source)



            if _coconut_match_check_7 is False:  #184 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #184 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #136 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Maybe'))(_coconut_union_Maybe)  #136 (line in Coconut source)
class Nothing(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut.collections.namedtuple("Nothing", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ()  #142 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

if TYPE_CHECKING:  #143 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #143 (line in Coconut source)
        __match_args__ = ('x',)  #143 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_3'):  #143 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #143 (line in Coconut source)
        @_coconut.property  #143 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_3':  #143 (line in Coconut source)
            raise _coconut.NotImplementedError()  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.NamedTuple("Just", [("x", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #143 (line in Coconut source)
        __slots__ = ()  #143 (line in Coconut source)
class Just(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut_data_fields_Just[_coconut_typevar_A_3], _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('x',)  #143 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #143 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #143 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        x: _coconut_typevar_A_3  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #143 (line in Coconut source)

if TYPE_CHECKING:  #136 (line in Coconut source)
    Maybe = _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    _coconut_union_Maybe.__union_variants__ = (Nothing, Just)  #136 (line in Coconut source)
    _coconut_union_Maybe.__union__ = _coconut_union_Maybe  #136 (line in Coconut source)
    Maybe = _coconut_union_Maybe  #136 (line in Coconut source)

deriving(Ord, "Read")(Maybe)  #190 (line in Coconut source)

nothing: Maybe[T.Any] = Nothing()  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #195 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def maybe(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> _coconut_typevar_B_2:  #195 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #195 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('0 default, func, m')  #198 (line in Coconut source)
    def maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #195 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #195 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #195 (line in Coconut source)
        while True:  #195 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #195 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            if not _coconut_match_check_8:  #200 (line in Coconut source)
                if TYPE_CHECKING:  #200 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #200 (line in Coconut source)
                    default = _coconut_sentinel  #200 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_args[0]  #200 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2]  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, Nothing):  #200 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, Nothing, 'Nothing', 0)  #200 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_8 = True  #200 (line in Coconut source)
                if _coconut_match_check_8:  #200 (line in Coconut source)
                    default = _coconut_match_set_name_default  #200 (line in Coconut source)

                    return default  #200 (line in Coconut source)

            if not _coconut_match_check_8:  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #201 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #201 (line in Coconut source)
                    func = _coconut_sentinel  #201 (line in Coconut source)
                    x = _coconut_sentinel  #201 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[1]  #201 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2]  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, Just):  #201 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_46, Just, 'Just', 1)  #201 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #201 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_47[0]  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_8 = True  #201 (line in Coconut source)
                if _coconut_match_check_8:  #201 (line in Coconut source)
                    func = _coconut_match_set_name_func  #201 (line in Coconut source)
                    x = _coconut_match_set_name_x  #201 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #201 (line in Coconut source)

            if not _coconut_match_check_8:  #202 (line in Coconut source)
                if TYPE_CHECKING:  #202 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #202 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #202 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #202 (line in Coconut source)
                    default = _coconut_sentinel  #202 (line in Coconut source)
                    func = _coconut_sentinel  #202 (line in Coconut source)
                    m = _coconut_sentinel  #202 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("default" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("default")  #202 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #202 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #202 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_48  #202 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_49  #202 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_50, Polymorphic):  #202 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_50  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_8 = True  #202 (line in Coconut source)
                if _coconut_match_check_8:  #202 (line in Coconut source)
                    default = _coconut_match_set_name_default  #202 (line in Coconut source)
                    func = _coconut_match_set_name_func  #202 (line in Coconut source)
                    m = _coconut_match_set_name_m  #202 (line in Coconut source)

                    try:  #202 (line in Coconut source)
                        _coconut_tre_check_0 = maybe is _coconut_recursive_func_0  #202 (line in Coconut source)
                    except _coconut.NameError:  #202 (line in Coconut source)
                        _coconut_tre_check_0 = False  #202 (line in Coconut source)
                    if _coconut_tre_check_0:  #202 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(default, func, (asTypeOf)(m, nothing))  #202 (line in Coconut source)
                        continue  #202 (line in Coconut source)
                    else:  #202 (line in Coconut source)
                        return _coconut_tail_call_of(maybe)(default, func, (asTypeOf)(m, nothing))  #202 (line in Coconut source)



# Either:



            if _coconut_match_check_8 is False:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def maybe[A, B]:', _coconut_match_args)  #195 (line in Coconut source)
            return None  #195 (line in Coconut source)

    _coconut_recursive_func_0 = maybe  #195 (line in Coconut source)



_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #233 (line in Coconut source)
class _coconut_union_Either(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #208 (line in Coconut source)
    """
    data Either a b = Left a | Right b
        deriving (Eq, Ord, Show, Read)
    """  #212 (line in Coconut source)

    __slots__ = ()  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #208 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]]]'  #208 (line in Coconut source)
    else:  #208 (line in Coconut source)
        _coconut_union_variants = ('Left', 'Right')  #208 (line in Coconut source)

    @staticmethod  #222 (line in Coconut source)
    def __pure__(x: T.Any) -> Either[T.Any, T.Any]:  #223 (line in Coconut source)
        return Right(x)  #223 (line in Coconut source)


    @staticmethod  #225 (line in Coconut source)
    def __fail__(msg: str) -> Either[T.Any, T.Any]:  #226 (line in Coconut source)
        return Left(msg)  #226 (line in Coconut source)


    if TYPE_CHECKING:  #228 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_3]:  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #228 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_7(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #228 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(self, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #228 (line in Coconut source)
                pass  #228 (line in Coconut source)
            else:  #228 (line in Coconut source)
                _coconut.match_must_be_total(self)  #228 (line in Coconut source)

    else:  #228 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #228 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #228 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #228 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #228 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #228 (line in Coconut source)
            if not _coconut_match_check_9:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #230 (line in Coconut source)
                    x = _coconut_sentinel  #230 (line in Coconut source)
                    func = _coconut_sentinel  #230 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #230 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #230 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Right):  #230 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, Right, 'Right', 1)  # type: _coconut.matched_fields  #230 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_52  #230 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #230 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_53[0]  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_9 = True  #230 (line in Coconut source)
                if _coconut_match_check_9:  #230 (line in Coconut source)
                    x = _coconut_match_set_name_x  #230 (line in Coconut source)
                    func = _coconut_match_set_name_func  #230 (line in Coconut source)

                    return Right(func(x))  #230 (line in Coconut source)

            if not _coconut_match_check_9:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #231 (line in Coconut source)
                    x = _coconut_sentinel  #231 (line in Coconut source)
                if _coconut_match_args_len == 2:  #231 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #231 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Left):  #231 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Left, 'Left', 1)  # type: _coconut.matched_fields  #231 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #231 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_55[0]  #231 (line in Coconut source)
                            if not _coconut_match_kwargs:  #231 (line in Coconut source)
                                _coconut_match_check_9 = True  #231 (line in Coconut source)
                if _coconut_match_check_9:  #231 (line in Coconut source)
                    x = _coconut_match_set_name_x  #231 (line in Coconut source)

                    return Left(x)  #231 (line in Coconut source)


            if _coconut_match_check_9 is False:  #228 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #228 (line in Coconut source)




    if TYPE_CHECKING:  #233 (line in Coconut source)
        @_coconut_tco  #233 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_4]:  # pyright: ignore[reportGeneralTypeIssues]  #233 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #233 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_8(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #233 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(self, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #233 (line in Coconut source)
                pass  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(self)  #233 (line in Coconut source)

    else:  #233 (line in Coconut source)
        @_coconut_tco  #233 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #234 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #233 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #233 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #233 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
            if not _coconut_match_check_10:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
                if TYPE_CHECKING:  #235 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #235 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #235 (line in Coconut source)
                    x = _coconut_sentinel  #235 (line in Coconut source)
                    func = _coconut_sentinel  #235 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #235 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #235 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, Right):  #235 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, Right, 'Right', 1)  # type: _coconut.matched_fields  #235 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_57  #235 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #235 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_58[0]  #235 (line in Coconut source)
                            if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                _coconut_match_check_10 = True  #235 (line in Coconut source)
                if _coconut_match_check_10:  #235 (line in Coconut source)
                    x = _coconut_match_set_name_x  #235 (line in Coconut source)
                    func = _coconut_match_set_name_func  #235 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #235 (line in Coconut source)

            if not _coconut_match_check_10:  #236 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
                if TYPE_CHECKING:  #236 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #236 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
                    x = _coconut_sentinel  #236 (line in Coconut source)
                if _coconut_match_args_len == 2:  #236 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #236 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Left):  #236 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Left, 'Left', 1)  # type: _coconut.matched_fields  #236 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #236 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_60[0]  #236 (line in Coconut source)
                            if not _coconut_match_kwargs:  #236 (line in Coconut source)
                                _coconut_match_check_10 = True  #236 (line in Coconut source)
                if _coconut_match_check_10:  #236 (line in Coconut source)
                    x = _coconut_match_set_name_x  #236 (line in Coconut source)

                    return Left(x)  #236 (line in Coconut source)


            if _coconut_match_check_10 is False:  #233 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args)  #233 (line in Coconut source)




    if TYPE_CHECKING:  #238 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], other: T.Any) -> Either[_coconut_typevar_L_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #238 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_9(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(self, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #238 (line in Coconut source)
                pass  #238 (line in Coconut source)
            else:  #238 (line in Coconut source)
                _coconut.match_must_be_total(self)  #238 (line in Coconut source)

    else:  #238 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Either[_coconut_typevar_L_0, _coconut_typevar_R_0]'}, classdict=_coconut.locals())  #238 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #238 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #238 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #238 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #238 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #238 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #238 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #238 (line in Coconut source)
            if not _coconut_match_check_11:  #240 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
                if TYPE_CHECKING:  #240 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #240 (line in Coconut source)
                    other = _coconut_sentinel  #240 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #240 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #240 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Left):  #240 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_61, Left, 'Left', 1)  # type: _coconut.matched_fields  #240 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_62  #240 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #240 (line in Coconut source)
                            if not _coconut_match_kwargs:  #240 (line in Coconut source)
                                _coconut_match_check_11 = True  #240 (line in Coconut source)
                if _coconut_match_check_11:  #240 (line in Coconut source)
                    other = _coconut_match_set_name_other  #240 (line in Coconut source)

                    return other  #240 (line in Coconut source)

            if not _coconut_match_check_11:  #241 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
                if TYPE_CHECKING:  #241 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #241 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #241 (line in Coconut source)
                    e = _coconut_sentinel  #241 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #241 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #241 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Right):  #241 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, Right, 'Right', 1)  # type: _coconut.matched_fields  #241 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #241 (line in Coconut source)
                            if not _coconut_match_kwargs:  #241 (line in Coconut source)
                                _coconut_match_check_11 = True  #241 (line in Coconut source)
                if _coconut_match_check_11:  #241 (line in Coconut source)
                    e = _coconut_match_set_name_e  #241 (line in Coconut source)

                    return e  #241 (line in Coconut source)


            if _coconut_match_check_11 is False:  #238 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #238 (line in Coconut source)




    __alt__ = __mappend__  #243 (line in Coconut source)

    if TYPE_CHECKING:  #245 (line in Coconut source)
        @_coconut_tco  #245 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_10(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(self, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #245 (line in Coconut source)
                pass  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                _coconut.match_must_be_total(self)  #245 (line in Coconut source)

    else:  #245 (line in Coconut source)
        @_coconut_tco  #245 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #246 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #245 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #245 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #245 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
            if not _coconut_match_check_12:  #247 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
                if TYPE_CHECKING:  #247 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #247 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #247 (line in Coconut source)
                    x = _coconut_sentinel  #247 (line in Coconut source)
                    func = _coconut_sentinel  #247 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #247 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #247 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Right):  #247 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_66, Right, 'Right', 1)  # type: _coconut.matched_fields  #247 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_67  #247 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #247 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_68[0]  #247 (line in Coconut source)
                            if not _coconut_match_kwargs:  #247 (line in Coconut source)
                                _coconut_match_check_12 = True  #247 (line in Coconut source)
                if _coconut_match_check_12:  #247 (line in Coconut source)
                    x = _coconut_match_set_name_x  #247 (line in Coconut source)
                    func = _coconut_match_set_name_func  #247 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Right, func(x))  #247 (line in Coconut source)

            if not _coconut_match_check_12:  #248 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
                if TYPE_CHECKING:  #248 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #248 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #248 (line in Coconut source)
                    e = _coconut_sentinel  #248 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #248 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #248 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Left):  #248 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Left, 'Left', 1)  # type: _coconut.matched_fields  #248 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #248 (line in Coconut source)
                            if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                _coconut_match_check_12 = True  #248 (line in Coconut source)
                if _coconut_match_check_12:  #248 (line in Coconut source)
                    e = _coconut_match_set_name_e  #248 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(e)  #248 (line in Coconut source)



            if _coconut_match_check_12 is False:  #245 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #245 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #208 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Either'))(_coconut_union_Either)  #208 (line in Coconut source)
if TYPE_CHECKING:  #214 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #214 (line in Coconut source)
        __match_args__ = ('x',)  #214 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_L_0') -> 'Left[_coconut_typevar_L_0, _coconut.typing.Any]':  #214 (line in Coconut source)
            raise _coconut.NotImplementedError()  #214 (line in Coconut source)
        @_coconut.property  #214 (line in Coconut source)
        def x(self) -> '_coconut_typevar_L_0':  #214 (line in Coconut source)
            raise _coconut.NotImplementedError()  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.NamedTuple("Left", [("x", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #214 (line in Coconut source)
        __slots__ = ()  #214 (line in Coconut source)
class Left(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Left[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('x',)  #214 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #214 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #214 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        x: _coconut_typevar_L_0  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

    def __bool__(self) -> bool:  #215 (line in Coconut source)
        return False  #215 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_R_0]:  #217 (line in Coconut source)
        return []  #217 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #217 (line in Coconut source)

if TYPE_CHECKING:  #219 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #219 (line in Coconut source)
        __match_args__ = ('x',)  #219 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_R_0') -> 'Right[_coconut.typing.Any, _coconut_typevar_R_0]':  #219 (line in Coconut source)
            raise _coconut.NotImplementedError()  #219 (line in Coconut source)
        @_coconut.property  #219 (line in Coconut source)
        def x(self) -> '_coconut_typevar_R_0':  #219 (line in Coconut source)
            raise _coconut.NotImplementedError()  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.NamedTuple("Right", [("x", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #219 (line in Coconut source)
        __slots__ = ()  #219 (line in Coconut source)
class Right(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Right[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #219 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('x',)  #219 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #219 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #219 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        x: _coconut_typevar_R_0  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #219 (line in Coconut source)

if TYPE_CHECKING:  #208 (line in Coconut source)
    Either = _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]]  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    _coconut_union_Either.__union_variants__ = (Left, Right)  #208 (line in Coconut source)
    _coconut_union_Either.__union__ = _coconut_union_Either  #208 (line in Coconut source)
    Either = _coconut_union_Either  #208 (line in Coconut source)

deriving(Ord, "Read")(Either)  #251 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #254 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #254 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def either(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> _coconut_typevar_C_0:  #254 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #254 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_match_params('0 left_func, right_func, e')  #257 (line in Coconut source)
    def either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #254 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #254 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #254 (line in Coconut source)
        while True:  #254 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #254 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #254 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
            if not _coconut_match_check_13:  #259 (line in Coconut source)
                if TYPE_CHECKING:  #259 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_sentinel  #259 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #259 (line in Coconut source)
                    left_func = _coconut_sentinel  #259 (line in Coconut source)
                    x = _coconut_sentinel  #259 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left_func" not in _coconut_match_kwargs):  #259 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_match_args[0]  #259 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2]  #259 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Left):  #259 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_data_fields(_coconut_match_temp_71, Left, 'Left', 1)  #259 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #259 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_13 = True  #259 (line in Coconut source)
                if _coconut_match_check_13:  #259 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #259 (line in Coconut source)
                    x = _coconut_match_set_name_x  #259 (line in Coconut source)

                    return _coconut_tail_call_of(left_func)(x)  #259 (line in Coconut source)

            if not _coconut_match_check_13:  #260 (line in Coconut source)
                if TYPE_CHECKING:  #260 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_sentinel  #260 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #260 (line in Coconut source)
                    right_func = _coconut_sentinel  #260 (line in Coconut source)
                    x = _coconut_sentinel  #260 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("right_func" not in _coconut_match_kwargs):  #260 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_match_args[1]  #260 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[2]  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Right):  #260 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_data_fields(_coconut_match_temp_73, Right, 'Right', 1)  #260 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #260 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[0]  #260 (line in Coconut source)
                            if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                _coconut_match_check_13 = True  #260 (line in Coconut source)
                if _coconut_match_check_13:  #260 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #260 (line in Coconut source)
                    x = _coconut_match_set_name_x  #260 (line in Coconut source)

                    return _coconut_tail_call_of(right_func)(x)  #260 (line in Coconut source)

            if not _coconut_match_check_13:  #261 (line in Coconut source)
                if TYPE_CHECKING:  #261 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_sentinel  #261 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_sentinel  #261 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #261 (line in Coconut source)
                    left_func = _coconut_sentinel  #261 (line in Coconut source)
                    right_func = _coconut_sentinel  #261 (line in Coconut source)
                    e = _coconut_sentinel  #261 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("left_func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("right_func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left_func")  #261 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right_func")  #261 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #261 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_match_temp_75  #261 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_match_temp_76  #261 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_77, Polymorphic):  #261 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_77  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_13 = True  #261 (line in Coconut source)
                if _coconut_match_check_13:  #261 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #261 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #261 (line in Coconut source)
                    e = _coconut_match_set_name_e  #261 (line in Coconut source)

                    try:  #261 (line in Coconut source)
                        _coconut_tre_check_0 = either is _coconut_recursive_func_1  #261 (line in Coconut source)
                    except _coconut.NameError:  #261 (line in Coconut source)
                        _coconut_tre_check_0 = False  #261 (line in Coconut source)
                    if _coconut_tre_check_0:  #261 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(left_func, right_func, (asTypeOf)(e, Right(())))  #261 (line in Coconut source)
                        continue  #261 (line in Coconut source)
                    else:  #261 (line in Coconut source)
                        return _coconut_tail_call_of(either)(left_func, right_func, (asTypeOf)(e, Right(())))  #261 (line in Coconut source)



# Char and String:


            if _coconut_match_check_13 is False:  #254 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def either[A, B, C]:', _coconut_match_args)  #254 (line in Coconut source)
            return None  #254 (line in Coconut source)

    _coconut_recursive_func_1 = either  #254 (line in Coconut source)



Char = str  #266 (line in Coconut source)
String = str  #267 (line in Coconut source)


# Tuples:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #273 (line in Coconut source)

def fst(pair: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])) -> _coconut_typevar_A_6:  #273 (line in Coconut source)
    """
    fst :: (a, b) -> a
    """  #276 (line in Coconut source)
    return pair[0]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst)  #273 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #280 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #280 (line in Coconut source)

def snd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7])) -> _coconut_typevar_B_7:  #280 (line in Coconut source)
    """
    snd :: (a, b) -> b
    """  #283 (line in Coconut source)
    return pair[1]  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd)  #280 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #287 (line in Coconut source)

def curry(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])], _coconut_typevar_C_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_8], _coconut_typevar_C_1]:  #287 (line in Coconut source)
    """
    curry :: ((a, b) -> c) -> a -> b -> c
    -- curry a function of a pair into a function of two arguments
    --  (see also curried to curry a Python function Haskell-style)
    """  #292 (line in Coconut source)
    return lambda x, y: func((x, y))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry)  #287 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #296 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #296 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #296 (line in Coconut source)

def uncurry(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_9], _coconut_typevar_C_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], _coconut_typevar_C_2]:  #296 (line in Coconut source)
    """
    uncurry :: (a -> b -> c) -> (a, b) -> c
    -- uncurry a function of two arguments into a function of a pair
    --  (see also uncurried to uncurry a Haskell-style function)
    """  #301 (line in Coconut source)
    return lambda pair: (func)(*pair)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry)  #296 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #305 (line in Coconut source)

def swap(pair: (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_10])) -> (_coconut.typing.Tuple[_coconut_typevar_B_10, _coconut_typevar_A_10]):  #305 (line in Coconut source)
    """
    import Data.Tuple
    swap :: (a, b) -> (b, a)
    """  #309 (line in Coconut source)
    return (pair[1], pair[0])  #310 (line in Coconut source)


# Miscellaneous functions:


#: id :: a -> a
#: -- Coconut's ident
if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #305 (line in Coconut source)


id = ident  #318 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #321 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #321 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #321 (line in Coconut source)

def dot(f: _coconut.typing.Callable[[_coconut_typevar_B_11], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_11]) -> _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_C_3]:  #321 (line in Coconut source)
    """
    dot :: (b -> c) -> (a -> b) -> a -> c
    dot = (.)
    -- Coconut's f .. g
    """  #326 (line in Coconut source)
    return _coconut_forward_compose(g, f)  #327 (line in Coconut source)


#: apply :: (a -> b) -> a -> b
#: apply = ($)
#: -- Coconut's call; see of for application that curries like Haskell's
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #321 (line in Coconut source)


apply = call  #333 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def until(cond: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_A_12], x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #336 (line in Coconut source)
    """
    until :: (a -> Bool) -> (a -> a) -> a -> a
    """  #339 (line in Coconut source)
    while True:  #336 (line in Coconut source)
        if cond(x):  #340 (line in Coconut source)
            return x  #341 (line in Coconut source)
        try:  #342 (line in Coconut source)
            _coconut_tre_check_0 = until is _coconut_recursive_func_2  #342 (line in Coconut source)
        except _coconut.NameError:  #342 (line in Coconut source)
            _coconut_tre_check_0 = False  #342 (line in Coconut source)
        if _coconut_tre_check_0:  #342 (line in Coconut source)
            (cond, func, x,) = (cond, func, func(x),)  #342 (line in Coconut source)
            continue  #342 (line in Coconut source)
        else:  #342 (line in Coconut source)
            return _coconut_tail_call_of(until)(cond, func, func(x))  #342 (line in Coconut source)
        return None  #336 (line in Coconut source)


_coconut_recursive_func_2 = until  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #336 (line in Coconut source)


class ErrorCall(Exception):  #345 (line in Coconut source)
    """
    The exception raised by error and undefined.
    """  #348 (line in Coconut source)


class EmptyStructure(ErrorCall, IndexError, ValueError):  #351 (line in Coconut source)
    """
    The ErrorCall raised by a function that needs at least one element (head,
    maximum, foldr1, ...). It's also the IndexError or ValueError that Python's
    own functions would raise.
    """  #356 (line in Coconut source)


def _require_some(name: str, kind: str="list") -> T.NoReturn:  #359 (line in Coconut source)
    """Raise GHC's error for calling a partial function with something empty."""  #360 (line in Coconut source)
    raise EmptyStructure(f"Prelude.{name}: empty {kind}") from None  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_require_some)  #359 (line in Coconut source)


class NonTermination(Exception):  #364 (line in Coconut source)
    """
    The exception raised when a value depends on itself (GHC's <<loop>>),
    as when mfix's knot is forced too early.
    """  #368 (line in Coconut source)
    def __str__(self) -> str:  #369 (line in Coconut source)
        return "<<loop>>"  #369 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #369 (line in Coconut source)

class FixIOException(Exception):  #372 (line in Coconut source)
    """
    The exception raised when fixIO's result is used before the action
    finishes.
    """  #376 (line in Coconut source)
    def __str__(self) -> str:  #377 (line in Coconut source)
        return "cyclic evaluation in fixIO"  #377 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #377 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #391 (line in Coconut source)
class _Knot():  #380 (line in Coconut source)
    """
    A thunk for a value that's still being computed: mfix passes one to
    its function and ties it to the result, and forcing it before then
    raises the exception it was made with.
    """  #385 (line in Coconut source)
    __slots__ = ("_value", "_exc")  #386 (line in Coconut source)

    def __init__(self, exc: type=NonTermination) -> None:  #388 (line in Coconut source)
        self._exc = exc  # NOQA (a knot is tied once, after it's made)  #389 (line in Coconut source)


    def tie(self, value: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #391 (line in Coconut source)
        self._value = value  # NOQA (a knot is tied once, after it's made)  #392 (line in Coconut source)
        return value  #393 (line in Coconut source)


    def __call__(self) -> T.Any:  #395 (line in Coconut source)
        if not (hasattr)(self, "_value"):  #396 (line in Coconut source)
            raise self._exc()  #397 (line in Coconut source)
        return self._value  #398 (line in Coconut source)


    def __repr__(self) -> str:  #400 (line in Coconut source)
        return "<knot>"  #400 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #400 (line in Coconut source)

def error(msg: str) -> T.NoReturn:  #403 (line in Coconut source)
    """
    error :: [Char] -> a
    """  #406 (line in Coconut source)
    raise ErrorCall(msg)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #403 (line in Coconut source)


def errorWithoutStackTrace(msg: str) -> T.NoReturn:  #410 (line in Coconut source)
    """
    errorWithoutStackTrace :: [Char] -> a
    """  #413 (line in Coconut source)
    raise ErrorCall(msg) from None  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithoutStackTrace)  #410 (line in Coconut source)


class _Undefined():  #417 (line in Coconut source)
    """
    undefined :: a
    -- undefined raises ErrorCall whenever it is used
    """  #421 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)

    def __repr__(self) -> str:  #424 (line in Coconut source)
        return "undefined"  #424 (line in Coconut source)


    def _raise(self, *args: T.Any, **kwargs: T.Any) -> T.NoReturn:  #426 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #427 (line in Coconut source)


    __call__ = __bool__ = __eq__ = __hash__ = __iter__ = __len__ = __getitem__ = _raise  #429 (line in Coconut source)

    def __getattr__(self, name: str) -> T.NoReturn:  #431 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #432 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #432 (line in Coconut source)

undefined: T.Any = _Undefined()  #435 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #435 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #438 (line in Coconut source)

def seq(x: object, y: _coconut_typevar_B_12) -> _coconut_typevar_B_12:  #438 (line in Coconut source)
    """
    seq :: a -> b -> b
    -- seq doesn't need to do anything, since Python is already strict
    """  #442 (line in Coconut source)
    return y  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #438 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #446 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def cbv(func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13], arg: _coconut_typevar_A_14) -> _coconut_typevar_B_13:  #446 (line in Coconut source)
    """
    cbv :: (a -> b) -> a -> b
    cbv = ($!)
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(func)(arg)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbv)  #446 (line in Coconut source)


__all__ = [  #454 (line in Coconut source)
    "Unit",  #455 (line in Coconut source)
    "Bool",  #456 (line in Coconut source)
    "not_",  #457 (line in Coconut source)
    "otherwise",  #458 (line in Coconut source)
    "Eq",  #459 (line in Coconut source)
    "Ord",  #460 (line in Coconut source)
    "Ordering",  #461 (line in Coconut source)
    "LT",  #462 (line in Coconut source)
    "EQ",  #463 (line in Coconut source)
    "GT",  #464 (line in Coconut source)
    "lt",  #465 (line in Coconut source)
    "eq",  #466 (line in Coconut source)
    "gt",  #467 (line in Coconut source)
    "compare",  #468 (line in Coconut source)
    "max",  #469 (line in Coconut source)
    "min",  #470 (line in Coconut source)
    "Maybe",  #471 (line in Coconut source)
    "Nothing",  #472 (line in Coconut source)
    "Just",  #473 (line in Coconut source)
    "nothing",  #474 (line in Coconut source)
    "maybe",  #475 (line in Coconut source)
    "Either",  #476 (line in Coconut source)
    "Left",  #477 (line in Coconut source)
    "Right",  #478 (line in Coconut source)
    "either",  #479 (line in Coconut source)
    "Char",  #480 (line in Coconut source)
    "String",  #481 (line in Coconut source)
    "fst",  #482 (line in Coconut source)
    "snd",  #483 (line in Coconut source)
    "curry",  #484 (line in Coconut source)
    "uncurry",  #485 (line in Coconut source)
    "swap",  #486 (line in Coconut source)
    "id",  #487 (line in Coconut source)
    "dot",  #488 (line in Coconut source)
    "apply",  #489 (line in Coconut source)
    "until",  #490 (line in Coconut source)
    "ErrorCall",  #491 (line in Coconut source)
    "NonTermination",  #492 (line in Coconut source)
    "FixIOException",  #493 (line in Coconut source)
    "error",  #494 (line in Coconut source)
    "errorWithoutStackTrace",  #495 (line in Coconut source)
    "undefined",  #496 (line in Coconut source)
    "seq",  #497 (line in Coconut source)
    "cbv"]  #498 (line in Coconut source)
