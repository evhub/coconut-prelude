#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbe644c7d

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What the modules of Control.Monad.Bayes share: a Measure, which is a program
of draws from distributions and of scores, and the steps of running one.

In Haskell, a model is polymorphic in its monad, and each way of inference is
a monad transformer. Here a model is a value that they all interpret.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
from itertools import accumulate as _accumulate  #10 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #11 (line in Coconut source)

from prelude.base.classes import Generalizable  #13 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import Pure  #13 (line in Coconut source)
from prelude.base.classes import asActionOf  #13 (line in Coconut source)
from prelude.base.trampoline import Bind  #14 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #16 (line in Coconut source)
from prelude.Numeric.Log import Log  #17 (line in Coconut source)
from prelude.Statistics.Distribution import probability  #18 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #18 (line in Coconut source)


class _coconut_union_Instruction(_coconut.union_base):  #21 (line in Coconut source)
    """What a model does, besides putting what it does together."""  #22 (line in Coconut source)
# a number between 0 and 1
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Random], _coconut.typing.Type[Draw], _coconut.typing.Type[Count], _coconut.typing.Type[Choice], _coconut.typing.Type[Score], _coconut.typing.Type[Lift]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Instruction]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('Random', 'Draw', 'Count', 'Choice', 'Score', 'Lift')  #21 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Instruction'))(_coconut_union_Instruction)  #21 (line in Coconut source)
class Random(_coconut_union_Instruction, _coconut.collections.namedtuple("Random", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

# a number from one of Statistics.Distribution's continuous distributions
class Draw(_coconut_union_Instruction, _coconut.typing.NamedTuple("Draw", [("dist", 'T.Any')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('dist',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        dist: T.Any  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dist,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dist',))  #26 (line in Coconut source)
# one from a discrete one
class Count(_coconut_union_Instruction, _coconut.typing.NamedTuple("Count", [("dist", 'T.Any')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('dist',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        dist: T.Any  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dist,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dist',))  #28 (line in Coconut source)
# one of some values, with their probabilities
class Choice(_coconut_union_Instruction, _coconut.typing.NamedTuple("Choice", [("values", '_coconut.typing.Sequence[T.Any]'), ("probabilities", '_coconut.typing.Sequence[float]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('values', 'probabilities')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        values: _coconut.typing.Sequence[T.Any]  #30 (line in Coconut source)
        probabilities: _coconut.typing.Sequence[float]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values, probabilities,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values', 'probabilities'))  #30 (line in Coconut source)
class Score(_coconut_union_Instruction, _coconut.typing.NamedTuple("Score", [("weight", 'Log')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('weight',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        weight: Log  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weight,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weight',))  #31 (line in Coconut source)
# an action that isn't seen by whatever runs the model, except as its result
class Lift(_coconut_union_Instruction, _coconut.typing.NamedTuple("Lift", [("action", 'T.Any')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('action',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        action: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #33 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Instruction = Random | Draw | Count | Choice | Score | Lift  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Instruction.__union_variants__ = (Random, Draw, Count, Choice, Score, Lift)  #21 (line in Coconut source)
    _coconut_union_Instruction.__union__ = _coconut_union_Instruction  #21 (line in Coconut source)
    Instruction = _coconut_union_Instruction  #21 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Measure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('action',)  #36 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Measure[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def action(self) -> 'T.Any':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Measure(_coconut.typing.NamedTuple("Measure", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Measure(_coconut_data_fields_Measure[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Generalizable, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    type Measure a = forall m. MonadMeasure m => m a
    type Distribution a = forall m. MonadDistribution m => m a
    -- a model, which is made from random, normal, bernoulli, …, and factor (a
    --  Distribution is one without any factors). It can be used in a monad
    --  transformer without lift
    """  #43 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('action',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        action: T.Any  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    @staticmethod  #44 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Measure[_coconut_typevar_B_0]:  #45 (line in Coconut source)
        return Measure(Pure(x))  #45 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Measure[_coconut_typevar_B_1]:  #47 (line in Coconut source)
        return Measure(Bind(self, lambda x: Measure(Pure(func(x)))))  #47 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Measure[_coconut_typevar_B_2]]) -> Measure[_coconut_typevar_B_2]:  #49 (line in Coconut source)
        return Measure(Bind(self, func))  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __liftIO__(io: Monadic[_coconut_typevar_B_3]) -> Measure[_coconut_typevar_B_3]:  #52 (line in Coconut source)
        return Measure(Lift(io))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def generalize(self) -> T.Any:  #54 (line in Coconut source)
# (what's bound to it might be in the transformer already)
        _coconut_case_match_to_0 = self.action  #56 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #57 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #57 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #57 (line in Coconut source)
            m = _coconut_sentinel  #57 (line in Coconut source)
            cont = _coconut_sentinel  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind):  #57 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #57 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0[0]  #57 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #57 (line in Coconut source)
                _coconut_case_match_check_0 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_0:  #57 (line in Coconut source)
            m = _coconut_match_set_name_m  #57 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
            return _coconut_tail_call_of(m.generalize().__bind__)(cont)  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
                _coconut_match_set_name_pure_ = _coconut_sentinel  #59 (line in Coconut source)
                pure_ = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #59 (line in Coconut source)
                _coconut_match_set_name_pure_ = _coconut_case_match_to_0  #59 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_case_match_check_0:  #59 (line in Coconut source)
                pure_ = _coconut_match_set_name_pure_  #59 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
                return pure_  #60 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
            return _coconut_tail_call_of(lift)(self)  #62 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return "<Measure>"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #64 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    Distribution = _coconut.TypeAliasType("Distribution", 'Measure[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    Distribution = _coconut_type_alias('Distribution', 'Measure[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #67 (line in Coconut source)


_done: Measure[Unit] = Measure(Pure(()))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def asMeasure(m: T.Any) -> Measure[T.Any]:  #72 (line in Coconut source)
    if (isinstance)(m, Measure):  #72 (line in Coconut source)
        return m  #72 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _done)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asMeasure)  #72 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    Conts = _coconut.TypeAliasType("Conts", '_coconut.typing.Union[T.Tuple[T.Any, ...], None]')  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    Conts = _coconut_type_alias('Conts', '_coconut.typing.Union[T.Tuple[T.Any, ...], None]', _coconut.globals())  #75 (line in Coconut source)



class _coconut_union_Step(_coconut.union_base):  #78 (line in Coconut source)
    """Where a model that's being run has got to, with what's to be done after it as a linked list."""  #79 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Done], _coconut.typing.Type[At]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Step]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('Done', 'At')  #78 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Step'))(_coconut_union_Step)  #78 (line in Coconut source)
class Done(_coconut_union_Step, _coconut.typing.NamedTuple("Done", [("x", 'T.Any')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('x',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        x: T.Any  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #80 (line in Coconut source)
class At(_coconut_union_Step, _coconut.typing.NamedTuple("At", [("instruction", 'T.Any'), ("conts", 'Conts')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('instruction', 'conts')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        instruction: T.Any  #81 (line in Coconut source)
        conts: Conts  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction, conts,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction', 'conts'))  #81 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    Step = Done | At  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_Step.__union_variants__ = (Done, At)  #78 (line in Coconut source)
    _coconut_union_Step.__union__ = _coconut_union_Step  #78 (line in Coconut source)
    Step = _coconut_union_Step  #78 (line in Coconut source)

class _Rest(_coconut.typing.NamedTuple("_Rest", [("conts", 'Conts')])):  #84 (line in Coconut source)
    """What's left of a model, as what's to be done after its next instruction."""  #85 (line in Coconut source)

    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('conts',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        conts: Conts  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

    def __call__(self, x: T.Any) -> Measure[T.Any]:  #87 (line in Coconut source)
        return Measure(Bind(Measure(Pure(x)), self))  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conts',))  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def start(m: T.Any) -> Step:  #90 (line in Coconut source)
    return _coconut_tail_call_of(_advance)(asMeasure(m).action, None)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def resume(x: T.Any, conts: Conts) -> Step:  #93 (line in Coconut source)
    return _coconut_tail_call_of(_advance)(Pure(x), conts)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resume)  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _advance(action: T.Any, conts: Conts) -> Step:  #96 (line in Coconut source)
    while True:  #96 (line in Coconut source)
        _coconut_case_match_to_1 = action  #97 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #98 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #98 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #98 (line in Coconut source)
            m = _coconut_sentinel  #98 (line in Coconut source)
            cont = _coconut_sentinel  #98 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Bind):  #98 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #98 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2[0]  #98 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_2[1]  #98 (line in Coconut source)
                _coconut_case_match_check_1 = True  #98 (line in Coconut source)
        if _coconut_case_match_check_1:  #98 (line in Coconut source)
            m = _coconut_match_set_name_m  #98 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #98 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #98 (line in Coconut source)
            try:  #99 (line in Coconut source)
                _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #99 (line in Coconut source)
            except _coconut.NameError:  #99 (line in Coconut source)
                _coconut_tre_check_0 = False  #99 (line in Coconut source)
            if _coconut_tre_check_0:  #99 (line in Coconut source)
                (action, conts,) = (asMeasure(m).action, (cont, conts),)  #99 (line in Coconut source)
                continue  #99 (line in Coconut source)
            else:  #99 (line in Coconut source)
                return _coconut_tail_call_of(_advance)(asMeasure(m).action, (cont, conts))  #99 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #100 (line in Coconut source)
                try: assert not _coconut.isinstance(action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #100 (line in Coconut source)
                finally: pass  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                x = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Pure):  #100 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #100 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #100 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_case_match_check_1:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    try: assert _coconut.isinstance(action, Pure)  #100 (line in Coconut source)
                    finally: pass  #100 (line in Coconut source)
                if conts is None:  #101 (line in Coconut source)
                    return Done(x)  #102 (line in Coconut source)
                func, others = conts  #103 (line in Coconut source)
                if not (isinstance)(func, _Rest):  #104 (line in Coconut source)
                    try:  #105 (line in Coconut source)
                        _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #105 (line in Coconut source)
                    except _coconut.NameError:  #105 (line in Coconut source)
                        _coconut_tre_check_0 = False  #105 (line in Coconut source)
                    if _coconut_tre_check_0:  #105 (line in Coconut source)
                        (action, conts,) = (asMeasure(func(x)).action, others,)  #105 (line in Coconut source)
                        continue  #105 (line in Coconut source)
                    else:  #105 (line in Coconut source)
                        return _coconut_tail_call_of(_advance)(asMeasure(func(x)).action, others)  #105 (line in Coconut source)

# (one after another, they'd be a stack of continuations that only call the next)
                inner = func.conts  #107 (line in Coconut source)
                try:  #108 (line in Coconut source)
                    _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #108 (line in Coconut source)
                except _coconut.NameError:  #108 (line in Coconut source)
                    _coconut_tre_check_0 = False  #108 (line in Coconut source)
                if _coconut_tre_check_0:  #108 (line in Coconut source)
                    (action, conts,) = (action, (  #108 (line in Coconut source)
                        others if inner is None else inner if others is None else (inner[0], (_Rest(inner[1]), others))),)  #109 (line in Coconut source)
                    continue  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    return _coconut_tail_call_of(_advance)(action, (  #108 (line in Coconut source)
                        others if inner is None else inner if others is None else (inner[0], (_Rest(inner[1]), others))))  #109 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                try: assert not _coconut.isinstance(action, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #111 (line in Coconut source)
                finally: pass  #111 (line in Coconut source)
            return At(action, conts)  #112 (line in Coconut source)
        return None  #96 (line in Coconut source)

_coconut_recursive_func_0 = _advance  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #96 (line in Coconut source)


def remaining(step: Step) -> Measure[T.Any]:  #115 (line in Coconut source)
    """What's left of a model, as one."""  #116 (line in Coconut source)
    _coconut_case_match_to_2 = step  #117 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #118 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
        x = _coconut_sentinel  #118 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Done):  #118 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Done and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Done, 'Done', 1)  #118 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #118 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #118 (line in Coconut source)
            _coconut_case_match_check_2 = True  #118 (line in Coconut source)
    if _coconut_case_match_check_2:  #118 (line in Coconut source)
        x = _coconut_match_set_name_x  #118 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #118 (line in Coconut source)
        return Measure(Pure(x))  #119 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #120 (line in Coconut source)
            _coconut_match_set_name_instruction = _coconut_sentinel  #120 (line in Coconut source)
            _coconut_match_set_name_conts = _coconut_sentinel  #120 (line in Coconut source)
            instruction = _coconut_sentinel  #120 (line in Coconut source)
            conts = _coconut_sentinel  #120 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, At):  #120 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is At and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, At, 'At', 2)  #120 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #120 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_match_temp_5[0]  #120 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_temp_5[1]  #120 (line in Coconut source)
                _coconut_case_match_check_2 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_2:  #120 (line in Coconut source)
            instruction = _coconut_match_set_name_instruction  #120 (line in Coconut source)
            conts = _coconut_match_set_name_conts  #120 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #120 (line in Coconut source)
            return Measure(Bind(Measure(instruction), _Rest(conts)))  #121 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Done) or _coconut.isinstance(_coconut_case_match_to_2, At):  #117 (line in Coconut source)
                _coconut.match_already_handled()  #117 (line in Coconut source)
            else:  #117 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #117 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #117 (line in Coconut source)
            try: assert not _coconut.isinstance(step, (Done, At))  #117 (line in Coconut source)
            finally: pass  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(remaining)  #115 (line in Coconut source)


def again(instruction: T.Any, conts: Conts, func: _coconut.typing.Callable[[Step], Measure[T.Any]]) -> Measure[T.Any]:  #124 (line in Coconut source)
    """Leaves an instruction to whatever runs the result, and goes on with func."""  #125 (line in Coconut source)
    return Measure(Bind(Measure(instruction), lambda x: func(resume(x, conts))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #124 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def byChance(instruction: T.Any, u: float) -> T.Any:  #129 (line in Coconut source)
        """What an instruction gives for a number between 0 and 1 that's chosen at random."""  #129 (line in Coconut source)

        if _coconut.isinstance(instruction, Random):  #132 (line in Coconut source)
            return u  #132 (line in Coconut source)
        if _coconut.isinstance(instruction, Count):  #133 (line in Coconut source)
            _coconut_case_dist_0 = instruction.dist  #133 (line in Coconut source)
            return _discrete_quantile(_coconut_case_dist_0, u, 0, 0.0)  #133 (line in Coconut source)
        if _coconut.isinstance(instruction, Draw):  #134 (line in Coconut source)
            _coconut_case_dist_1 = instruction.dist  #134 (line in Coconut source)
            return quantile(_coconut_case_dist_1, u)  #134 (line in Coconut source)
        if _coconut.isinstance(instruction, Choice):  #135 (line in Coconut source)
            values = instruction.values  #135 (line in Coconut source)
            ps = instruction.probabilities  #135 (line in Coconut source)
            return values[pick(ps, u)]  #135 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(instruction: T.Any, u: float) -> None:  #129 (line in Coconut source)
        if _coconut.isinstance(instruction, Random) or _coconut.isinstance(instruction, Count) or _coconut.isinstance(instruction, Draw) or _coconut.isinstance(instruction, Choice):  #129 (line in Coconut source)
            pass  #129 (line in Coconut source)
        else:  #129 (line in Coconut source)
            _coconut.match_must_be_total(instruction)  #129 (line in Coconut source)

else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('1 instruction, u', {"instruction": 'T.Any', "u": 'float', "return": 'T.Any'})  #130 (line in Coconut source)
    def byChance(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """What an instruction gives for a number between 0 and 1 that's chosen at random."""  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Random):  #132 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Random and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Random, 'Random', 0)  #132 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_7  #132 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                u = _coconut_match_set_name_u  #132 (line in Coconut source)

                return u  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Count):  #133 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Count and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Count, 'Count', 1)  #133 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_10  #133 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_dist = _coconut_match_temp_11[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                dist = _coconut_match_set_name_dist  #133 (line in Coconut source)
                u = _coconut_match_set_name_u  #133 (line in Coconut source)

                return _coconut_tail_call_of(_discrete_quantile)(dist, u, 0, 0.0)  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Draw):  #134 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Draw and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Draw, 'Draw', 1)  #134 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_13  #134 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_dist = _coconut_match_temp_14[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                dist = _coconut_match_set_name_dist  #134 (line in Coconut source)
                u = _coconut_match_set_name_u  #134 (line in Coconut source)

                return _coconut_tail_call_of(quantile)(dist, u)  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Choice):  #135 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Choice and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, Choice, 'Choice', 2)  #135 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_16  #135 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_17[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_ps = _coconut_match_temp_17[1]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                values = _coconut_match_set_name_values  #135 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #135 (line in Coconut source)
                u = _coconut_match_set_name_u  #135 (line in Coconut source)

                return values[pick(ps, u)]  #135 (line in Coconut source)



        if _coconut_match_check_0 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def byChance:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




def pick(ps: _coconut.typing.Sequence[float], u: float) -> int:  #138 (line in Coconut source)
    """The index that a number from 0 to 1 is for."""  #139 (line in Coconut source)
    sums = [*_accumulate(ps),]  #140 (line in Coconut source)
    return min(_bisect_right(sums, u * sums[-1]), len(ps) - 1)  #141 (line in Coconut source)


#: how much of a discrete distribution is left out where there's no end to it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick)  #138 (line in Coconut source)


_negligible = 1e-15  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _discrete_quantile(dist: T.Any, u: float, n: int, before: float) -> int:  #148 (line in Coconut source)
    while True:  #148 (line in Coconut source)
        upto = before + probability(dist, n)  #149 (line in Coconut source)
        if u < upto or upto > 1 - _negligible:  #150 (line in Coconut source)
            return n  #150 (line in Coconut source)
        try:  #150 (line in Coconut source)
            _coconut_tre_check_0 = _discrete_quantile is _coconut_recursive_func_1  #150 (line in Coconut source)
        except _coconut.NameError:  #150 (line in Coconut source)
            _coconut_tre_check_0 = False  #150 (line in Coconut source)
        if _coconut_tre_check_0:  #150 (line in Coconut source)
            (dist, u, n, before,) = (dist, u, n + 1, upto,)  #150 (line in Coconut source)
            continue  #150 (line in Coconut source)
        else:  #150 (line in Coconut source)
            return _coconut_tail_call_of(_discrete_quantile)(dist, u, n + 1, upto)  #150 (line in Coconut source)
        return None  #148 (line in Coconut source)


_coconut_recursive_func_1 = _discrete_quantile  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discrete_quantile)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def outcomes(dist: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, float])]:  #153 (line in Coconut source)
    """The values of a discrete distribution, until the rest hardly ever happen."""  #154 (line in Coconut source)

    def next_(state: (_coconut.typing.Tuple[int, float])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, float]), (_coconut.typing.Tuple[int, float])])]:  #156 (line in Coconut source)
        n, before = state  #157 (line in Coconut source)
        if before > 1 - _negligible:  #158 (line in Coconut source)
            return None  #159 (line in Coconut source)
        p = probability(dist, n)  #160 (line in Coconut source)
        return ((n, p), (n + 1, before + p))  #161 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "float": lambda: float})  #156 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(next_, (0, 0.0))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcomes)  #153 (line in Coconut source)


__all__ = [  #166 (line in Coconut source)
    "Instruction",  #167 (line in Coconut source)
    "Random",  #168 (line in Coconut source)
    "Draw",  #169 (line in Coconut source)
    "Choice",  #170 (line in Coconut source)
    "Score",  #171 (line in Coconut source)
    "Lift",  #172 (line in Coconut source)
    "Measure",  #173 (line in Coconut source)
    "Distribution",  #174 (line in Coconut source)
    "asMeasure",  #175 (line in Coconut source)
    "Conts",  #176 (line in Coconut source)
    "Step",  #177 (line in Coconut source)
    "Done",  #178 (line in Coconut source)
    "At",  #179 (line in Coconut source)
    "start",  #180 (line in Coconut source)
    "resume",  #181 (line in Coconut source)
    "remaining",  #182 (line in Coconut source)
    "again",  #183 (line in Coconut source)
    "byChance",  #184 (line in Coconut source)
    "pick",  #185 (line in Coconut source)
    "outcomes"]  #186 (line in Coconut source)
