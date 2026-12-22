#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3deecc1f

# Compiled with Coconut version 3.4.0-post_dev17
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
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import bot  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import Polymorphic  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.util import deriving  #17 (line in Coconut source)


#: Haskell's (), whose only value is ()
if TYPE_CHECKING:  #21 (line in Coconut source)
    Unit: _coconut.typing.TypeAlias = 'T.Tuple[()]'  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Unit = _coconut_type_alias('Unit', 'T.Tuple[()]', _coconut.globals())  #21 (line in Coconut source)



# Bool:

Bool = bool  #26 (line in Coconut source)


def not_(x: bool) -> bool:  #29 (line in Coconut source)
    """
    not_ :: Bool -> Bool
    not_ = not
    """  #33 (line in Coconut source)
    return not x  #34 (line in Coconut source)


#: otherwise :: Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #29 (line in Coconut source)


otherwise: bool = True  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


# Eq and Ord:


class Eq(T.Protocol):  #44 (line in Coconut source)
    """
    class Eq a where
        (==), (/=) :: a -> a -> Bool
    -- Eq is just Python's __eq__ and __ne__
    """  #49 (line in Coconut source)
    def __eq__(self, other: T.Any, /) -> bool:  #50 (line in Coconut source)
        return bot  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

class Ord(Eq, T.Protocol):  #53 (line in Coconut source)
    """
    class Eq a => Ord a where
        compare :: a -> a -> Ordering
        (<), (<=), (>), (>=) :: a -> a -> Bool
        max, min :: a -> a -> a
    -- Ord is just Python's __lt__, __le__, __gt__, and __ge__
    """  #60 (line in Coconut source)
    def __lt__(self, other: T.Any, /) -> bool:  #61 (line in Coconut source)
        return bot  #61 (line in Coconut source)

    def __le__(self, other: T.Any, /) -> bool:  #62 (line in Coconut source)
        return bot  #62 (line in Coconut source)

    def __gt__(self, other: T.Any, /) -> bool:  #63 (line in Coconut source)
        return bot  #63 (line in Coconut source)

    def __ge__(self, other: T.Any, /) -> bool:  #64 (line in Coconut source)
        return bot  #64 (line in Coconut source)


# Ordering:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)

class _coconut_union_Ordering(_coconut.union_base):  #70 (line in Coconut source)
    """
    data Ordering = LT | EQ | GT
        deriving (Eq, Ord, Enum, Bounded, Show, Read)
    -- the canonical instances are lt, eq, and gt
    """  #75 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LT], _coconut.typing.Type[EQ], _coconut.typing.Type[GT]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Ordering]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('LT', 'EQ', 'GT')  #70 (line in Coconut source)

    @staticmethod  #86 (line in Coconut source)
    def __mempty__() -> Ordering:  #87 (line in Coconut source)
        return EQ()  #87 (line in Coconut source)


    if TYPE_CHECKING:  #89 (line in Coconut source)
        def __mappend__(self: Ordering, other: Ordering) -> Ordering:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #89 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Ordering, other: Ordering) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
            if _coconut.isinstance(self, EQ) or _coconut.isinstance(self, LT) or _coconut.isinstance(self, GT):  #89 (line in Coconut source)
                pass  #89 (line in Coconut source)
            else:  #89 (line in Coconut source)
                _coconut.match_must_be_total(self)  #89 (line in Coconut source)

    else:  #89 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Ordering', "return": 'Ordering'}, classdict=_coconut.locals())  #89 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #89 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #89 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
            if not _coconut_match_check_0:  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
                if TYPE_CHECKING:  #91 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #91 (line in Coconut source)
                    other = _coconut_sentinel  #91 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, EQ):  #91 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, EQ, 'EQ', 0)  #91 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #91 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    other = _coconut_match_set_name_other  #91 (line in Coconut source)

                    return other  #91 (line in Coconut source)

            if not _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
                if TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_sentinel  #92 (line in Coconut source)
                    o = _coconut_sentinel  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("o" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                    _coconut_match_set_name_o = _coconut_match_args[0]  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    _coconut_match_check_0 = False  #92 (line in Coconut source)
                    if not _coconut_match_check_0:  #92 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #92 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, LT):  #92 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, LT, 'LT', 0)  #92 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)

                    if not _coconut_match_check_0:  #92 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #92 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, GT):  #92 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, GT, 'GT', 0)  #92 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)


                if _coconut_match_check_0:  #92 (line in Coconut source)
                    o = _coconut_match_set_name_o  #92 (line in Coconut source)

                    return o  #92 (line in Coconut source)



            if _coconut_match_check_0 is False:  #89 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #89 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Ordering'))(_coconut_union_Ordering)  #70 (line in Coconut source)
class LT(_coconut_union_Ordering, _coconut.collections.namedtuple("LT", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

    def __bool__(self) -> bool:  #78 (line in Coconut source)
        return True  #78 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

class EQ(_coconut_union_Ordering, _coconut.collections.namedtuple("EQ", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)


class GT(_coconut_union_Ordering, _coconut.collections.namedtuple("GT", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

    def __bool__(self) -> bool:  #83 (line in Coconut source)
        return True  #83 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    Ordering = LT | EQ | GT  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_Ordering.__union_variants__ = (LT, EQ, GT)  #70 (line in Coconut source)
    _coconut_union_Ordering.__union__ = _coconut_union_Ordering  #70 (line in Coconut source)
    Ordering = _coconut_union_Ordering  #70 (line in Coconut source)

deriving(Ord, "Enum", "Bounded", "Read")(Ordering)  #95 (line in Coconut source)

lt: Ordering = LT()  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
eq: Ordering = EQ()  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
gt: Ordering = GT()  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='Ord', infer_variance=True)  #102 (line in Coconut source)
    def compare(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> Ordering:  #102 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #102 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"return": 'Ordering'})  #102 (line in Coconut source)
    def compare(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """
    compare :: Ord a => a -> a -> Ordering
    """  #102 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #102 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #107 (line in Coconut source)
                x = _coconut_sentinel  #107 (line in Coconut source)
                y = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #107 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)
                y = _coconut_match_set_name_y  #107 (line in Coconut source)
                if x == y:  #107 (line in Coconut source)

                    return eq  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_1 = False  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #108 (line in Coconut source)
                x = _coconut_sentinel  #108 (line in Coconut source)
                y = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                y = _coconut_match_set_name_y  #108 (line in Coconut source)
                if x < y:  #108 (line in Coconut source)

                    return lt  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_1 = False  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)

                return gt  #109 (line in Coconut source)



        if _coconut_match_check_1 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compare[A <: Ord]:', _coconut_match_args)  #102 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", bound='Ord', infer_variance=True)  #112 (line in Coconut source)

def max(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #112 (line in Coconut source)
    """
    max :: Ord a => a -> a -> a
    -- unlike Python's max, max takes exactly two arguments
    --  (see maximum for the maximum of a Foldable)
    """  #117 (line in Coconut source)
    return y if x <= y else x  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max)  #112 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", bound='Ord', infer_variance=True)  #121 (line in Coconut source)

def min(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #121 (line in Coconut source)
    """
    min :: Ord a => a -> a -> a
    -- unlike Python's min, min takes exactly two arguments
    --  (see minimum for the minimum of a Foldable)
    """  #126 (line in Coconut source)
    return x if x <= y else y  #127 (line in Coconut source)


# Maybe:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min)  #121 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #155 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #160 (line in Coconut source)
class _coconut_union_Maybe(_coconut.union_base, Monadic[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #133 (line in Coconut source)
    """
    data Maybe a = Nothing | Just a
        deriving (Eq, Ord, Show, Read)
    -- the canonical instance of Nothing is nothing
    """  #138 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]], ...]]'  #133 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Maybe[_coconut.typing.Any]]]'  #133 (line in Coconut source)
    else:  #133 (line in Coconut source)
        _coconut_union_variants = ('Nothing', 'Just')  #133 (line in Coconut source)

    @staticmethod  #143 (line in Coconut source)
    def __pure__(x: T.Any) -> Maybe[T.Any]:  #144 (line in Coconut source)
        return Just(x)  #144 (line in Coconut source)


    @staticmethod  #146 (line in Coconut source)
    def __fail__(msg: str) -> Maybe[T.Any]:  #147 (line in Coconut source)
        return Nothing()  #147 (line in Coconut source)


    @staticmethod  #149 (line in Coconut source)
    def __mempty__() -> Maybe[T.Any]:  #150 (line in Coconut source)
        return Nothing()  #150 (line in Coconut source)


    @staticmethod  #152 (line in Coconut source)
    def __empty__() -> Maybe[T.Any]:  #153 (line in Coconut source)
        return Nothing()  #153 (line in Coconut source)


    if TYPE_CHECKING:  #155 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> Maybe[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #155 (line in Coconut source)
            if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #155 (line in Coconut source)
                pass  #155 (line in Coconut source)
            else:  #155 (line in Coconut source)
                _coconut.match_must_be_total(self)  #155 (line in Coconut source)

    else:  #155 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #155 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #155 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #155 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
            if not _coconut_match_check_2:  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #157 (line in Coconut source)
                    x = _coconut_sentinel  #157 (line in Coconut source)
                    func = _coconut_sentinel  #157 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #157 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #157 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Just):  #157 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  #157 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_12  #157 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #157 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #157 (line in Coconut source)
                            if not _coconut_match_kwargs:  #157 (line in Coconut source)
                                _coconut_match_check_2 = True  #157 (line in Coconut source)
                if _coconut_match_check_2:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)
                    func = _coconut_match_set_name_func  #157 (line in Coconut source)

                    return Just(func(x))  #157 (line in Coconut source)

            if not _coconut_match_check_2:  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
                if TYPE_CHECKING:  #158 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                if _coconut_match_args_len == 2:  #158 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #158 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Nothing):  #158 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Nothing, 'Nothing', 0)  #158 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #158 (line in Coconut source)
                            if not _coconut_match_kwargs:  #158 (line in Coconut source)
                                _coconut_match_check_2 = True  #158 (line in Coconut source)
                if _coconut_match_check_2:  #158 (line in Coconut source)

                    return Nothing()  #158 (line in Coconut source)


            if _coconut_match_check_2 is False:  #155 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #155 (line in Coconut source)




    if TYPE_CHECKING:  #160 (line in Coconut source)
        @_coconut_tco  #160 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> Maybe[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #160 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #160 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Maybe[_coconut_typevar_B_1]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #160 (line in Coconut source)
            if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #160 (line in Coconut source)
                pass  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                _coconut.match_must_be_total(self)  #160 (line in Coconut source)

    else:  #160 (line in Coconut source)
        @_coconut_tco  #160 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #161 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #160 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #160 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #160 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #160 (line in Coconut source)
            if not _coconut_match_check_3:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #162 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #162 (line in Coconut source)
                    x = _coconut_sentinel  #162 (line in Coconut source)
                    func = _coconut_sentinel  #162 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #162 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #162 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Just):  #162 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  #162 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_17  #162 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #162 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #162 (line in Coconut source)
                            if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                _coconut_match_check_3 = True  #162 (line in Coconut source)
                if _coconut_match_check_3:  #162 (line in Coconut source)
                    x = _coconut_match_set_name_x  #162 (line in Coconut source)
                    func = _coconut_match_set_name_func  #162 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #162 (line in Coconut source)

            if not _coconut_match_check_3:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                if _coconut_match_args_len == 2:  #163 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #163 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Nothing):  #163 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  #163 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #163 (line in Coconut source)
                            if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                _coconut_match_check_3 = True  #163 (line in Coconut source)
                if _coconut_match_check_3:  #163 (line in Coconut source)

                    return Nothing()  #163 (line in Coconut source)


            if _coconut_match_check_3 is False:  #160 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args)  #160 (line in Coconut source)




    if TYPE_CHECKING:  #165 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #165 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #165 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_3(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #165 (line in Coconut source)
            if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #165 (line in Coconut source)
                pass  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(self)  #165 (line in Coconut source)

    else:  #165 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Maybe[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #165 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #165 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #165 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #165 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
            if not _coconut_match_check_4:  #167 (line in Coconut source)
                if TYPE_CHECKING:  #167 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #167 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #167 (line in Coconut source)
                    x = _coconut_sentinel  #167 (line in Coconut source)
                    y = _coconut_sentinel  #167 (line in Coconut source)
                if _coconut_match_args_len == 2:  #167 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #167 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #167 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_21, Just)) and (_coconut.isinstance(_coconut_match_temp_22, Just)):  #167 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Just, 'Just', 1)  #167 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Just, 'Just', 1)  #167 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #167 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #167 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_24[0]  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_4 = True  #167 (line in Coconut source)
                if _coconut_match_check_4:  #167 (line in Coconut source)
                    x = _coconut_match_set_name_x  #167 (line in Coconut source)
                    y = _coconut_match_set_name_y  #167 (line in Coconut source)

                    return Just(mappend(x, y))  #167 (line in Coconut source)

            if not _coconut_match_check_4:  #168 (line in Coconut source)
                if TYPE_CHECKING:  #168 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #168 (line in Coconut source)
                    m = _coconut_sentinel  #168 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #168 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Just):  #168 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  #168 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #168 (line in Coconut source)
                            if not _coconut_match_kwargs:  #168 (line in Coconut source)
                                _coconut_match_check_4 = True  #168 (line in Coconut source)
                if _coconut_match_check_4:  #168 (line in Coconut source)
                    m = _coconut_match_set_name_m  #168 (line in Coconut source)

                    return m  #168 (line in Coconut source)

            if not _coconut_match_check_4:  #169 (line in Coconut source)
                if TYPE_CHECKING:  #169 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #169 (line in Coconut source)
                    other = _coconut_sentinel  #169 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #169 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #169 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Nothing):  #169 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  #169 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_28  #169 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #169 (line in Coconut source)
                            if not _coconut_match_kwargs:  #169 (line in Coconut source)
                                _coconut_match_check_4 = True  #169 (line in Coconut source)
                if _coconut_match_check_4:  #169 (line in Coconut source)
                    other = _coconut_match_set_name_other  #169 (line in Coconut source)

                    return other  #169 (line in Coconut source)


            if _coconut_match_check_4 is False:  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #165 (line in Coconut source)




    if TYPE_CHECKING:  #171 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> Maybe[_coconut_typevar_A_3]:  # pyright: ignore[reportGeneralTypeIssues]  #171 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #171 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_4(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #171 (line in Coconut source)
            if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(self)  #171 (line in Coconut source)

    else:  #171 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Maybe[_coconut_typevar_A_3]'}, classdict=_coconut.locals())  #171 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #171 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #171 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            if not _coconut_match_check_5:  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #173 (line in Coconut source)
                    m = _coconut_sentinel  #173 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #173 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Just):  #173 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  #173 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #173 (line in Coconut source)
                            if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                _coconut_match_check_5 = True  #173 (line in Coconut source)
                if _coconut_match_check_5:  #173 (line in Coconut source)
                    m = _coconut_match_set_name_m  #173 (line in Coconut source)

                    return m  #173 (line in Coconut source)

            if not _coconut_match_check_5:  #174 (line in Coconut source)
                if TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #174 (line in Coconut source)
                    other = _coconut_sentinel  #174 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #174 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #174 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Nothing):  #174 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  #174 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_33  #174 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #174 (line in Coconut source)
                            if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                _coconut_match_check_5 = True  #174 (line in Coconut source)
                if _coconut_match_check_5:  #174 (line in Coconut source)
                    other = _coconut_match_set_name_other  #174 (line in Coconut source)

                    return other  #174 (line in Coconut source)


            if _coconut_match_check_5 is False:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__:', _coconut_match_args)  #171 (line in Coconut source)




    if TYPE_CHECKING:  #176 (line in Coconut source)
        @_coconut_tco  #176 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #176 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #176 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_5(self: _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]], func: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #176 (line in Coconut source)
            if _coconut.isinstance(self, Just) or _coconut.isinstance(self, Nothing):  #176 (line in Coconut source)
                pass  #176 (line in Coconut source)
            else:  #176 (line in Coconut source)
                _coconut.match_must_be_total(self)  #176 (line in Coconut source)

    else:  #176 (line in Coconut source)
        @_coconut_tco  #176 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #177 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #176 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #176 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #176 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #176 (line in Coconut source)
            if not _coconut_match_check_6:  #178 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #178 (line in Coconut source)
                    x = _coconut_sentinel  #178 (line in Coconut source)
                    func = _coconut_sentinel  #178 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #178 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #178 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Just):  #178 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  #178 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_36  #178 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #178 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #178 (line in Coconut source)
                            if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                _coconut_match_check_6 = True  #178 (line in Coconut source)
                if _coconut_match_check_6:  #178 (line in Coconut source)
                    x = _coconut_match_set_name_x  #178 (line in Coconut source)
                    func = _coconut_match_set_name_func  #178 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Just, func(x))  #178 (line in Coconut source)

            if not _coconut_match_check_6:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #179 (line in Coconut source)
                    m = _coconut_sentinel  #179 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #179 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Nothing):  #179 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Nothing, 'Nothing', 0)  #179 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_6 = True  #179 (line in Coconut source)
                if _coconut_match_check_6:  #179 (line in Coconut source)
                    m = _coconut_match_set_name_m  #179 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(m)  #179 (line in Coconut source)



            if _coconut_match_check_6 is False:  #176 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #176 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #133 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Maybe'))(_coconut_union_Maybe)  #133 (line in Coconut source)
class Nothing(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut.collections.namedtuple("Nothing", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ()  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)

if TYPE_CHECKING:  #140 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #140 (line in Coconut source)
        __match_args__ = ('x',)  #140 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_3'):  #140 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #140 (line in Coconut source)
        @_coconut.property  #140 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_3':  #140 (line in Coconut source)
            raise _coconut.NotImplementedError()  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    class _coconut_data_fields_Just(_coconut.typing.NamedTuple("Just", [("x", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #140 (line in Coconut source)
        __slots__ = ()  #140 (line in Coconut source)
class Just(_coconut_union_Maybe[_coconut_typevar_A_3], _coconut_data_fields_Just[_coconut_typevar_A_3], _coconut.union_variant, Monadic[_coconut_typevar_A_3]):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('x',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        x: _coconut_typevar_A_3  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #140 (line in Coconut source)

if TYPE_CHECKING:  #133 (line in Coconut source)
    Maybe = _coconut.typing.Union[Nothing[_coconut_typevar_A_3], Just[_coconut_typevar_A_3]]  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    _coconut_union_Maybe.__union_variants__ = (Nothing, Just)  #133 (line in Coconut source)
    _coconut_union_Maybe.__union__ = _coconut_union_Maybe  #133 (line in Coconut source)
    Maybe = _coconut_union_Maybe  #133 (line in Coconut source)

deriving(Ord, "Read")(Maybe)  #182 (line in Coconut source)

nothing: Maybe[T.Any] = Nothing()  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


if TYPE_CHECKING:  #187 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #187 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def maybe(default: _coconut_typevar_B_2, func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_2], m: Maybe[_coconut_typevar_A_4]) -> _coconut_typevar_B_2:  #187 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #187 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    @_coconut_match_params('0 default, func, m')  #190 (line in Coconut source)
    def maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
        """
    maybe :: b -> (a -> b) -> Maybe a -> b
    """  #187 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #187 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #187 (line in Coconut source)
        while True:  #187 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #187 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #187 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
            if not _coconut_match_check_7:  #192 (line in Coconut source)
                if TYPE_CHECKING:  #192 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #192 (line in Coconut source)
                    default = _coconut_sentinel  #192 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_args[0]  #192 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2]  #192 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_40, Nothing):  #192 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_40, Nothing, 'Nothing', 0)  #192 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #192 (line in Coconut source)
                            if not _coconut_match_kwargs:  #192 (line in Coconut source)
                                _coconut_match_check_7 = True  #192 (line in Coconut source)
                if _coconut_match_check_7:  #192 (line in Coconut source)
                    default = _coconut_match_set_name_default  #192 (line in Coconut source)

                    return default  #192 (line in Coconut source)

            if not _coconut_match_check_7:  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #193 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #193 (line in Coconut source)
                    func = _coconut_sentinel  #193 (line in Coconut source)
                    x = _coconut_sentinel  #193 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[1]  #193 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2]  #193 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Just):  #193 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_42, Just, 'Just', 1)  #193 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #193 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_43[0]  #193 (line in Coconut source)
                            if not _coconut_match_kwargs:  #193 (line in Coconut source)
                                _coconut_match_check_7 = True  #193 (line in Coconut source)
                if _coconut_match_check_7:  #193 (line in Coconut source)
                    func = _coconut_match_set_name_func  #193 (line in Coconut source)
                    x = _coconut_match_set_name_x  #193 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #193 (line in Coconut source)

            if not _coconut_match_check_7:  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #194 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #194 (line in Coconut source)
                    default = _coconut_sentinel  #194 (line in Coconut source)
                    func = _coconut_sentinel  #194 (line in Coconut source)
                    m = _coconut_sentinel  #194 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("default" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("default")  #194 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #194 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #194 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_46, Polymorphic):  #194 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_44  #194 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_45  #194 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_46  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_7 = True  #194 (line in Coconut source)
                if _coconut_match_check_7:  #194 (line in Coconut source)
                    default = _coconut_match_set_name_default  #194 (line in Coconut source)
                    func = _coconut_match_set_name_func  #194 (line in Coconut source)
                    m = _coconut_match_set_name_m  #194 (line in Coconut source)

                    try:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = maybe is _coconut_recursive_func_0  #194 (line in Coconut source)
                    except _coconut.NameError:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = False  #194 (line in Coconut source)
                    if _coconut_tre_check_0:  #194 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(default, func, (asTypeOf)(m, nothing))  #194 (line in Coconut source)
                        continue  #194 (line in Coconut source)
                    else:  #194 (line in Coconut source)
                        return _coconut_tail_call_of(maybe)(default, func, (asTypeOf)(m, nothing))  #194 (line in Coconut source)



# Either:



            if _coconut_match_check_7 is False:  #187 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def maybe[A, B]:', _coconut_match_args)  #187 (line in Coconut source)
            return None  #187 (line in Coconut source)

    _coconut_recursive_func_0 = maybe  #187 (line in Coconut source)



_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #220 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #225 (line in Coconut source)
class _coconut_union_Either(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #200 (line in Coconut source)
    """
    data Either a b = Left a | Right b
        deriving (Eq, Ord, Show, Read)
    """  #204 (line in Coconut source)

    __slots__ = ()  #200 (line in Coconut source)
    if TYPE_CHECKING:  #200 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #200 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Either[_coconut.typing.Any, _coconut.typing.Any]]]'  #200 (line in Coconut source)
    else:  #200 (line in Coconut source)
        _coconut_union_variants = ('Left', 'Right')  #200 (line in Coconut source)

    @staticmethod  #214 (line in Coconut source)
    def __pure__(x: T.Any) -> Either[T.Any, T.Any]:  #215 (line in Coconut source)
        return Right(x)  #215 (line in Coconut source)


    @staticmethod  #217 (line in Coconut source)
    def __fail__(msg: str) -> Either[T.Any, T.Any]:  #218 (line in Coconut source)
        return Left(msg)  #218 (line in Coconut source)


    if TYPE_CHECKING:  #220 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_3]:  # pyright: ignore[reportGeneralTypeIssues]  #220 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #220 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_6(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_B_3]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #220 (line in Coconut source)
            if _coconut.isinstance(self, Right) or _coconut.isinstance(self, Left):  #220 (line in Coconut source)
                pass  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(self)  #220 (line in Coconut source)

    else:  #220 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #220 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #220 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #220 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #220 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #220 (line in Coconut source)
            if not _coconut_match_check_8:  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
                if TYPE_CHECKING:  #222 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #222 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #222 (line in Coconut source)
                    x = _coconut_sentinel  #222 (line in Coconut source)
                    func = _coconut_sentinel  #222 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #222 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #222 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Right):  #222 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, Right, 'Right', 1)  #222 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_48  #222 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #222 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_49[0]  #222 (line in Coconut source)
                            if not _coconut_match_kwargs:  #222 (line in Coconut source)
                                _coconut_match_check_8 = True  #222 (line in Coconut source)
                if _coconut_match_check_8:  #222 (line in Coconut source)
                    x = _coconut_match_set_name_x  #222 (line in Coconut source)
                    func = _coconut_match_set_name_func  #222 (line in Coconut source)

                    return Right(func(x))  #222 (line in Coconut source)

            if not _coconut_match_check_8:  #223 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
                if TYPE_CHECKING:  #223 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #223 (line in Coconut source)
                    x = _coconut_sentinel  #223 (line in Coconut source)
                if _coconut_match_args_len == 2:  #223 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Left):  #223 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Left, 'Left', 1)  #223 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #223 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_51[0]  #223 (line in Coconut source)
                            if not _coconut_match_kwargs:  #223 (line in Coconut source)
                                _coconut_match_check_8 = True  #223 (line in Coconut source)
                if _coconut_match_check_8:  #223 (line in Coconut source)
                    x = _coconut_match_set_name_x  #223 (line in Coconut source)

                    return Left(x)  #223 (line in Coconut source)


            if _coconut_match_check_8 is False:  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args)  #220 (line in Coconut source)




    if TYPE_CHECKING:  #225 (line in Coconut source)
        @_coconut_tco  #225 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> Either[_coconut_typevar_L_0, _coconut_typevar_B_4]:  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #225 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_7(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Either[_coconut_typevar_L_0, _coconut_typevar_B_4]]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
            if _coconut.isinstance(self, Right) or _coconut.isinstance(self, Left):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(self)  #225 (line in Coconut source)

    else:  #225 (line in Coconut source)
        @_coconut_tco  #225 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #226 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #225 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #225 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #225 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
            if not _coconut_match_check_9:  #227 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
                if TYPE_CHECKING:  #227 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #227 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #227 (line in Coconut source)
                    x = _coconut_sentinel  #227 (line in Coconut source)
                    func = _coconut_sentinel  #227 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #227 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #227 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, Right):  #227 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_52, Right, 'Right', 1)  #227 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_53  #227 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #227 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_54[0]  #227 (line in Coconut source)
                            if not _coconut_match_kwargs:  #227 (line in Coconut source)
                                _coconut_match_check_9 = True  #227 (line in Coconut source)
                if _coconut_match_check_9:  #227 (line in Coconut source)
                    x = _coconut_match_set_name_x  #227 (line in Coconut source)
                    func = _coconut_match_set_name_func  #227 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #227 (line in Coconut source)

            if not _coconut_match_check_9:  #228 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
                if TYPE_CHECKING:  #228 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #228 (line in Coconut source)
                    x = _coconut_sentinel  #228 (line in Coconut source)
                if _coconut_match_args_len == 2:  #228 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #228 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, Left):  #228 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, Left, 'Left', 1)  #228 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #228 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_56[0]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_9 = True  #228 (line in Coconut source)
                if _coconut_match_check_9:  #228 (line in Coconut source)
                    x = _coconut_match_set_name_x  #228 (line in Coconut source)

                    return Left(x)  #228 (line in Coconut source)


            if _coconut_match_check_9 is False:  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args)  #225 (line in Coconut source)




    if TYPE_CHECKING:  #230 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], other: T.Any) -> Either[_coconut_typevar_L_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #230 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_8(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], other: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
            if _coconut.isinstance(self, Left) or _coconut.isinstance(self, Right):  #230 (line in Coconut source)
                pass  #230 (line in Coconut source)
            else:  #230 (line in Coconut source)
                _coconut.match_must_be_total(self)  #230 (line in Coconut source)

    else:  #230 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Either[_coconut_typevar_L_0, _coconut_typevar_R_0]'}, classdict=_coconut.locals())  #230 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #230 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #230 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #230 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #230 (line in Coconut source)
            if not _coconut_match_check_10:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
                if TYPE_CHECKING:  #232 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #232 (line in Coconut source)
                    other = _coconut_sentinel  #232 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #232 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #232 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, Left):  #232 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_57, Left, 'Left', 1)  #232 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_58  #232 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #232 (line in Coconut source)
                            if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                _coconut_match_check_10 = True  #232 (line in Coconut source)
                if _coconut_match_check_10:  #232 (line in Coconut source)
                    other = _coconut_match_set_name_other  #232 (line in Coconut source)

                    return other  #232 (line in Coconut source)

            if not _coconut_match_check_10:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
                if TYPE_CHECKING:  #233 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #233 (line in Coconut source)
                    e = _coconut_sentinel  #233 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #233 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #233 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Right):  #233 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Right, 'Right', 1)  #233 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #233 (line in Coconut source)
                            if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                _coconut_match_check_10 = True  #233 (line in Coconut source)
                if _coconut_match_check_10:  #233 (line in Coconut source)
                    e = _coconut_match_set_name_e  #233 (line in Coconut source)

                    return e  #233 (line in Coconut source)


            if _coconut_match_check_10 is False:  #230 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args)  #230 (line in Coconut source)




    __alt__ = __mappend__  #235 (line in Coconut source)

    if TYPE_CHECKING:  #237 (line in Coconut source)
        @_coconut_tco  #237 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #237 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #237 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_9(self: _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]], func: T.Any) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #237 (line in Coconut source)
            if _coconut.isinstance(self, Right) or _coconut.isinstance(self, Left):  #237 (line in Coconut source)
                pass  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                _coconut.match_must_be_total(self)  #237 (line in Coconut source)

    else:  #237 (line in Coconut source)
        @_coconut_tco  #237 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #238 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #237 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #237 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #237 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #237 (line in Coconut source)
            if not _coconut_match_check_11:  #239 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
                if TYPE_CHECKING:  #239 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #239 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #239 (line in Coconut source)
                    x = _coconut_sentinel  #239 (line in Coconut source)
                    func = _coconut_sentinel  #239 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #239 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #239 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Right):  #239 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_62, Right, 'Right', 1)  #239 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_63  #239 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #239 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_64[0]  #239 (line in Coconut source)
                            if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                _coconut_match_check_11 = True  #239 (line in Coconut source)
                if _coconut_match_check_11:  #239 (line in Coconut source)
                    x = _coconut_match_set_name_x  #239 (line in Coconut source)
                    func = _coconut_match_set_name_func  #239 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Right, func(x))  #239 (line in Coconut source)

            if not _coconut_match_check_11:  #240 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
                if TYPE_CHECKING:  #240 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #240 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #240 (line in Coconut source)
                    e = _coconut_sentinel  #240 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #240 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #240 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0]  #240 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, Left):  #240 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Left, 'Left', 1)  #240 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #240 (line in Coconut source)
                            if not _coconut_match_kwargs:  #240 (line in Coconut source)
                                _coconut_match_check_11 = True  #240 (line in Coconut source)
                if _coconut_match_check_11:  #240 (line in Coconut source)
                    e = _coconut_match_set_name_e  #240 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(e)  #240 (line in Coconut source)



            if _coconut_match_check_11 is False:  #237 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__:', _coconut_match_args)  #237 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #200 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Either'))(_coconut_union_Either)  #200 (line in Coconut source)
if TYPE_CHECKING:  #206 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.Tuple['_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #206 (line in Coconut source)
        __match_args__ = ('x',)  #206 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_L_0') -> 'Left[_coconut_typevar_L_0, _coconut.typing.Any]':  #206 (line in Coconut source)
            raise _coconut.NotImplementedError()  #206 (line in Coconut source)
        @_coconut.property  #206 (line in Coconut source)
        def x(self) -> '_coconut_typevar_L_0':  #206 (line in Coconut source)
            raise _coconut.NotImplementedError()  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    class _coconut_data_fields_Left(_coconut.typing.NamedTuple("Left", [("x", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #206 (line in Coconut source)
        __slots__ = ()  #206 (line in Coconut source)
class Left(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Left[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #206 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ('x',)  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        x: _coconut_typevar_L_0  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)

    def __bool__(self) -> bool:  #207 (line in Coconut source)
        return False  #207 (line in Coconut source)


    def __toList__(self) -> T.Tuple[()]:  #209 (line in Coconut source)
        return ()  #209 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #209 (line in Coconut source)

if TYPE_CHECKING:  #211 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #211 (line in Coconut source)
        __match_args__ = ('x',)  #211 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_R_0') -> 'Right[_coconut.typing.Any, _coconut_typevar_R_0]':  #211 (line in Coconut source)
            raise _coconut.NotImplementedError()  #211 (line in Coconut source)
        @_coconut.property  #211 (line in Coconut source)
        def x(self) -> '_coconut_typevar_R_0':  #211 (line in Coconut source)
            raise _coconut.NotImplementedError()  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    class _coconut_data_fields_Right(_coconut.typing.NamedTuple("Right", [("x", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_L_0, _coconut_typevar_R_0]):  #211 (line in Coconut source)
        __slots__ = ()  #211 (line in Coconut source)
class Right(_coconut_union_Either[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut_data_fields_Right[_coconut_typevar_L_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('x',)  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        x: _coconut_typevar_R_0  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #211 (line in Coconut source)

if TYPE_CHECKING:  #200 (line in Coconut source)
    Either = _coconut.typing.Union[Left[_coconut_typevar_L_0, _coconut_typevar_R_0], Right[_coconut_typevar_L_0, _coconut_typevar_R_0]]  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    _coconut_union_Either.__union_variants__ = (Left, Right)  #200 (line in Coconut source)
    _coconut_union_Either.__union__ = _coconut_union_Either  #200 (line in Coconut source)
    Either = _coconut_union_Either  #200 (line in Coconut source)

deriving(Ord, "Read")(Either)  #243 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #246 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #246 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def either(left_func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_C_0], right_func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_C_0], e: Either[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> _coconut_typevar_C_0:  #246 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #246 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('0 left_func, right_func, e')  #249 (line in Coconut source)
    def either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """
    either :: (a -> c) -> (b -> c) -> Either a b -> c
    """  #246 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #246 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #246 (line in Coconut source)
        while True:  #246 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #246 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #246 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
            if not _coconut_match_check_12:  #251 (line in Coconut source)
                if TYPE_CHECKING:  #251 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_sentinel  #251 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #251 (line in Coconut source)
                    left_func = _coconut_sentinel  #251 (line in Coconut source)
                    x = _coconut_sentinel  #251 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("left_func" not in _coconut_match_kwargs):  #251 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_match_args[0]  #251 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[2]  #251 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Left):  #251 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, Left, 'Left', 1)  #251 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #251 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_68[0]  #251 (line in Coconut source)
                            if not _coconut_match_kwargs:  #251 (line in Coconut source)
                                _coconut_match_check_12 = True  #251 (line in Coconut source)
                if _coconut_match_check_12:  #251 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #251 (line in Coconut source)
                    x = _coconut_match_set_name_x  #251 (line in Coconut source)

                    return _coconut_tail_call_of(left_func)(x)  #251 (line in Coconut source)

            if not _coconut_match_check_12:  #252 (line in Coconut source)
                if TYPE_CHECKING:  #252 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_sentinel  #252 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #252 (line in Coconut source)
                    right_func = _coconut_sentinel  #252 (line in Coconut source)
                    x = _coconut_sentinel  #252 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("right_func" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_match_args[1]  #252 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[2]  #252 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Right):  #252 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_data_fields(_coconut_match_temp_69, Right, 'Right', 1)  #252 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #252 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_70[0]  #252 (line in Coconut source)
                            if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                _coconut_match_check_12 = True  #252 (line in Coconut source)
                if _coconut_match_check_12:  #252 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #252 (line in Coconut source)
                    x = _coconut_match_set_name_x  #252 (line in Coconut source)

                    return _coconut_tail_call_of(right_func)(x)  #252 (line in Coconut source)

            if not _coconut_match_check_12:  #253 (line in Coconut source)
                if TYPE_CHECKING:  #253 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                    _coconut_match_set_name_left_func = _coconut_sentinel  #253 (line in Coconut source)
                    _coconut_match_set_name_right_func = _coconut_sentinel  #253 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #253 (line in Coconut source)
                    left_func = _coconut_sentinel  #253 (line in Coconut source)
                    right_func = _coconut_sentinel  #253 (line in Coconut source)
                    e = _coconut_sentinel  #253 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("left_func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("right_func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left_func")  #253 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right_func")  #253 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #253 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_73, Polymorphic):  #253 (line in Coconut source)
                        _coconut_match_set_name_left_func = _coconut_match_temp_71  #253 (line in Coconut source)
                        _coconut_match_set_name_right_func = _coconut_match_temp_72  #253 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_73  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_12 = True  #253 (line in Coconut source)
                if _coconut_match_check_12:  #253 (line in Coconut source)
                    left_func = _coconut_match_set_name_left_func  #253 (line in Coconut source)
                    right_func = _coconut_match_set_name_right_func  #253 (line in Coconut source)
                    e = _coconut_match_set_name_e  #253 (line in Coconut source)

                    try:  #253 (line in Coconut source)
                        _coconut_tre_check_0 = either is _coconut_recursive_func_1  #253 (line in Coconut source)
                    except _coconut.NameError:  #253 (line in Coconut source)
                        _coconut_tre_check_0 = False  #253 (line in Coconut source)
                    if _coconut_tre_check_0:  #253 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(left_func, right_func, (asTypeOf)(e, Right(())))  #253 (line in Coconut source)
                        continue  #253 (line in Coconut source)
                    else:  #253 (line in Coconut source)
                        return _coconut_tail_call_of(either)(left_func, right_func, (asTypeOf)(e, Right(())))  #253 (line in Coconut source)



# Char and String:


            if _coconut_match_check_12 is False:  #246 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def either[A, B, C]:', _coconut_match_args)  #246 (line in Coconut source)
            return None  #246 (line in Coconut source)

    _coconut_recursive_func_1 = either  #246 (line in Coconut source)



Char = str  #258 (line in Coconut source)
String = str  #259 (line in Coconut source)


# Tuples:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #265 (line in Coconut source)

def fst(pair: (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])) -> _coconut_typevar_A_6:  #265 (line in Coconut source)
    """
    fst :: (a, b) -> a
    """  #268 (line in Coconut source)
    return pair[0]  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst)  #265 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #272 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #272 (line in Coconut source)

def snd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7])) -> _coconut_typevar_B_7:  #272 (line in Coconut source)
    """
    snd :: (a, b) -> b
    """  #275 (line in Coconut source)
    return pair[1]  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd)  #272 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #279 (line in Coconut source)

def curry(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])], _coconut_typevar_C_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_B_8], _coconut_typevar_C_1]:  #279 (line in Coconut source)
    """
    curry :: ((a, b) -> c) -> a -> b -> c
    -- curry a function of a pair into a function of two arguments
    --  (see also curried to curry a Python function Haskell-style)
    """  #284 (line in Coconut source)
    return lambda x, y: func((x, y))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry)  #279 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #288 (line in Coconut source)

def uncurry(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_9], _coconut_typevar_C_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], _coconut_typevar_C_2]:  #288 (line in Coconut source)
    """
    uncurry :: (a -> b -> c) -> (a, b) -> c
    -- uncurry a function of two arguments into a function of a pair
    --  (see also uncurried to uncurry a Haskell-style function)
    """  #293 (line in Coconut source)
    return lambda pair: (func)(*pair)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry)  #288 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #297 (line in Coconut source)

def swap(pair: (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_10])) -> (_coconut.typing.Tuple[_coconut_typevar_B_10, _coconut_typevar_A_10]):  #297 (line in Coconut source)
    """
    import Data.Tuple
    swap :: (a, b) -> (b, a)
    """  #301 (line in Coconut source)
    return (pair[1], pair[0])  #302 (line in Coconut source)


# Miscellaneous functions:


#: id :: a -> a
#: -- Coconut's ident
if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #297 (line in Coconut source)


id = ident  #310 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #313 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #313 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #313 (line in Coconut source)

def dot(f: _coconut.typing.Callable[[_coconut_typevar_B_11], _coconut_typevar_C_3], g: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_11]) -> _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_C_3]:  #313 (line in Coconut source)
    """
    dot :: (b -> c) -> (a -> b) -> a -> c
    dot = (.)
    -- Coconut's f .. g
    """  #318 (line in Coconut source)
    return _coconut_forward_compose(g, f)  #319 (line in Coconut source)


#: apply :: (a -> b) -> a -> b
#: apply = ($)
#: -- Coconut's call; see of for application that curries like Haskell's
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #313 (line in Coconut source)


apply = call  #325 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def until(cond: _coconut.typing.Callable[[_coconut_typevar_A_12], bool], func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_A_12], x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #328 (line in Coconut source)
    """
    until :: (a -> Bool) -> (a -> a) -> a -> a
    """  #331 (line in Coconut source)
    while True:  #328 (line in Coconut source)
        if cond(x):  #332 (line in Coconut source)
            return x  #333 (line in Coconut source)
        try:  #334 (line in Coconut source)
            _coconut_tre_check_0 = until is _coconut_recursive_func_2  #334 (line in Coconut source)
        except _coconut.NameError:  #334 (line in Coconut source)
            _coconut_tre_check_0 = False  #334 (line in Coconut source)
        if _coconut_tre_check_0:  #334 (line in Coconut source)
            (cond, func, x,) = (cond, func, func(x),)  #334 (line in Coconut source)
            continue  #334 (line in Coconut source)
        else:  #334 (line in Coconut source)
            return _coconut_tail_call_of(until)(cond, func, func(x))  #334 (line in Coconut source)
        return None  #328 (line in Coconut source)


_coconut_recursive_func_2 = until  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(until)  #328 (line in Coconut source)


class ErrorCall(Exception):  #337 (line in Coconut source)
    """
    The exception raised by error and undefined.
    """  #340 (line in Coconut source)


class NonTermination(Exception):  #343 (line in Coconut source)
    """
    The exception raised when a value depends on itself (GHC's <<loop>>),
    as when mfix's knot is forced too early.
    """  #347 (line in Coconut source)
    def __str__(self) -> str:  #348 (line in Coconut source)
        return "<<loop>>"  #348 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #348 (line in Coconut source)

class FixIOException(Exception):  #351 (line in Coconut source)
    """
    The exception raised when fixIO's result is used before the action
    finishes.
    """  #355 (line in Coconut source)
    def __str__(self) -> str:  #356 (line in Coconut source)
        return "cyclic evaluation in fixIO"  #356 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #356 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #370 (line in Coconut source)
class _Knot():  #359 (line in Coconut source)
    """
    A thunk for a value that's still being computed: mfix passes one to
    its function and ties it to the result, and forcing it before then
    raises the exception it was made with.
    """  #364 (line in Coconut source)
    __slots__ = ("_value", "_exc")  #365 (line in Coconut source)

    def __init__(self, exc: type=NonTermination) -> None:  #367 (line in Coconut source)
        self._exc = exc  # NOQA (a knot is tied once, after it's made)  #368 (line in Coconut source)


    def tie(self, value: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #370 (line in Coconut source)
        self._value = value  # NOQA (a knot is tied once, after it's made)  #371 (line in Coconut source)
        return value  #372 (line in Coconut source)


    def __call__(self) -> T.Any:  #374 (line in Coconut source)
        if not (hasattr)(self, "_value"):  #375 (line in Coconut source)
            raise self._exc()  #376 (line in Coconut source)
        return self._value  #377 (line in Coconut source)


    def __repr__(self) -> str:  #379 (line in Coconut source)
        return "<knot>"  #379 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #379 (line in Coconut source)

def error(msg: str) -> T.NoReturn:  #382 (line in Coconut source)
    """
    error :: [Char] -> a
    """  #385 (line in Coconut source)
    raise ErrorCall(msg)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error)  #382 (line in Coconut source)


def errorWithoutStackTrace(msg: str) -> T.NoReturn:  #389 (line in Coconut source)
    """
    errorWithoutStackTrace :: [Char] -> a
    """  #392 (line in Coconut source)
    raise ErrorCall(msg) from None  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithoutStackTrace)  #389 (line in Coconut source)


class _Undefined():  #396 (line in Coconut source)
    """
    undefined :: a
    -- undefined raises ErrorCall whenever it is used
    """  #400 (line in Coconut source)
    __slots__ = ()  #401 (line in Coconut source)

    def __repr__(self) -> str:  #403 (line in Coconut source)
        return "undefined"  #403 (line in Coconut source)


    def _raise(self, *args: T.Any, **kwargs: T.Any) -> T.NoReturn:  #405 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #406 (line in Coconut source)


    __call__ = __bool__ = __eq__ = __hash__ = __iter__ = __len__ = __getitem__ = _raise  #408 (line in Coconut source)

    def __getattr__(self, name: str) -> T.NoReturn:  #410 (line in Coconut source)
        raise ErrorCall("Prelude.undefined")  #411 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #411 (line in Coconut source)

undefined: T.Any = _Undefined()  #414 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #417 (line in Coconut source)

def seq(x: object, y: _coconut_typevar_B_12) -> _coconut_typevar_B_12:  #417 (line in Coconut source)
    """
    seq :: a -> b -> b
    -- seq doesn't need to do anything, since Python is already strict
    """  #421 (line in Coconut source)
    return y  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #417 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #425 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def cbv(func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13], arg: _coconut_typevar_A_14) -> _coconut_typevar_B_13:  #425 (line in Coconut source)
    """
    cbv :: (a -> b) -> a -> b
    cbv = ($!)
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(func)(arg)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cbv)  #425 (line in Coconut source)


__all__ = [  #433 (line in Coconut source)
    "Unit",  #434 (line in Coconut source)
    "Bool",  #435 (line in Coconut source)
    "not_",  #436 (line in Coconut source)
    "otherwise",  #437 (line in Coconut source)
    "Eq",  #438 (line in Coconut source)
    "Ord",  #439 (line in Coconut source)
    "Ordering",  #440 (line in Coconut source)
    "LT",  #441 (line in Coconut source)
    "EQ",  #442 (line in Coconut source)
    "GT",  #443 (line in Coconut source)
    "lt",  #444 (line in Coconut source)
    "eq",  #445 (line in Coconut source)
    "gt",  #446 (line in Coconut source)
    "compare",  #447 (line in Coconut source)
    "max",  #448 (line in Coconut source)
    "min",  #449 (line in Coconut source)
    "Maybe",  #450 (line in Coconut source)
    "Nothing",  #451 (line in Coconut source)
    "Just",  #452 (line in Coconut source)
    "nothing",  #453 (line in Coconut source)
    "maybe",  #454 (line in Coconut source)
    "Either",  #455 (line in Coconut source)
    "Left",  #456 (line in Coconut source)
    "Right",  #457 (line in Coconut source)
    "either",  #458 (line in Coconut source)
    "Char",  #459 (line in Coconut source)
    "String",  #460 (line in Coconut source)
    "fst",  #461 (line in Coconut source)
    "snd",  #462 (line in Coconut source)
    "curry",  #463 (line in Coconut source)
    "uncurry",  #464 (line in Coconut source)
    "swap",  #465 (line in Coconut source)
    "id",  #466 (line in Coconut source)
    "dot",  #467 (line in Coconut source)
    "apply",  #468 (line in Coconut source)
    "until",  #469 (line in Coconut source)
    "ErrorCall",  #470 (line in Coconut source)
    "NonTermination",  #471 (line in Coconut source)
    "FixIOException",  #472 (line in Coconut source)
    "error",  #473 (line in Coconut source)
    "errorWithoutStackTrace",  #474 (line in Coconut source)
    "undefined",  #475 (line in Coconut source)
    "seq",  #476 (line in Coconut source)
    "cbv"]  #477 (line in Coconut source)
