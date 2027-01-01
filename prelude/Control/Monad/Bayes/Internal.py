#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfbcf638b

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_Instruction = _coconut.class_named(_coconut_py_str('Instruction'))(_coconut_union_Instruction)  #21 (line in Coconut source)
class Random(_coconut_union_Instruction, _coconut.collections.namedtuple("Random", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

# a number from one of Statistics.Distribution's continuous distributions
class Draw(_coconut_union_Instruction, _coconut.NamedTuple("Draw", [("dist", 'T.Any')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('dist',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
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
class Count(_coconut_union_Instruction, _coconut.NamedTuple("Count", [("dist", 'T.Any')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('dist',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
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
class Choice(_coconut_union_Instruction, _coconut.NamedTuple("Choice", [("values", '_coconut.typing.Sequence[T.Any]'), ("probabilities", '_coconut.typing.Sequence[float]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('values', 'probabilities')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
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
class Score(_coconut_union_Instruction, _coconut.NamedTuple("Score", [("weight", 'Log')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('weight',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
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
class Lift(_coconut_union_Instruction, _coconut.NamedTuple("Lift", [("action", 'T.Any')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('action',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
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
    Instruction: _coconut.typing.TypeAlias = Random | Draw | Count | Choice | Score | Lift  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Instruction.__union_variants__ = (Random, Draw, Count, Choice, Score, Lift)  #21 (line in Coconut source)
    _coconut_union_Instruction.__union__ = _coconut_union_Instruction  #21 (line in Coconut source)
    Instruction = _coconut_union_Instruction  #21 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #57 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Measure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('action',)  #36 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Measure[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def action(self) -> 'T.Any':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Measure(_coconut.NamedTuple("Measure", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        action: T.Any  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)

    @staticmethod  #44 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Measure[_coconut_typevar_B_0]:  #45 (line in Coconut source)
        return Measure(Pure(x))  #45 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Measure[_coconut_typevar_B_1]:  #47 (line in Coconut source)
        return Measure(  #47 (line in Coconut source)
            Bind(self, lambda x: Measure(Pure(func(x)))))  #48 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Measure[_coconut_typevar_B_2]]) -> Measure[_coconut_typevar_B_2]:  #51 (line in Coconut source)
        return Measure(Bind(self, func))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __liftIO__(io: Monadic[_coconut_typevar_B_3]) -> Measure[_coconut_typevar_B_3]:  #57 (line in Coconut source)
        return Measure(Lift(io))  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def generalize(self) -> T.Any:  #59 (line in Coconut source)
        # (what's bound to it might be in the transformer already)
        _coconut_case_match_to_0 = self.action  #61 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #62 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #62 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #62 (line in Coconut source)
            m = _coconut.unmatched  #62 (line in Coconut source)
            cont = _coconut.unmatched  #62 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #62 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #62 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #62 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0[0]  #62 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #62 (line in Coconut source)
                _coconut_case_match_check_0 = True  #62 (line in Coconut source)
        if _coconut_case_match_check_0:  #62 (line in Coconut source)
            m = _coconut_match_set_name_m  #62 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #62 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
            return _coconut_tail_call_of(m.generalize().__bind__)(cont)  #63 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #64 (line in Coconut source)
                _coconut_match_set_name_pure_ = _coconut.unmatched  #64 (line in Coconut source)
                pure_ = _coconut.unmatched  #64 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #64 (line in Coconut source)
                _coconut_match_set_name_pure_ = _coconut_case_match_to_0  #64 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_case_match_check_0:  #64 (line in Coconut source)
                pure_ = _coconut_match_set_name_pure_  #64 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
                return pure_  #65 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
            return _coconut_tail_call_of(lift)(self)  #67 (line in Coconut source)


    def __repr__(self) -> str:  #69 (line in Coconut source)
        return "<Measure>"  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #69 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    Distribution = _coconut.TypeAliasType("Distribution", 'Measure[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Distribution = _coconut_type_alias('Distribution', 'Measure[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #72 (line in Coconut source)


_done: Measure[Unit] = Measure(Pure(()))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def asMeasure(m: T.Any) -> Measure[T.Any]:  #77 (line in Coconut source)
    if (_coconut.isinstance)(m, Measure):  #78 (line in Coconut source)
        return m  #78 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _done)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asMeasure)  #77 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    Conts = _coconut.TypeAliasType("Conts", '_coconut.typing.Union[T.Tuple[T.Any, ...], None]')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    Conts = _coconut_type_alias('Conts', '_coconut.typing.Union[T.Tuple[T.Any, ...], None]', _coconut.globals())  #82 (line in Coconut source)



class _coconut_union_Step(_coconut.union_base):  #85 (line in Coconut source)
    """Where a model that's being run has got to, with what's to be done after it as a linked list."""  #86 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Done], _coconut.typing.Type[At]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Step]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('Done', 'At')  #85 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Step = _coconut.class_named(_coconut_py_str('Step'))(_coconut_union_Step)  #85 (line in Coconut source)
class Done(_coconut_union_Step, _coconut.NamedTuple("Done", [("x", 'T.Any')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('x',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        x: T.Any  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #87 (line in Coconut source)
class At(_coconut_union_Step, _coconut.NamedTuple("At", [("instruction", 'T.Any'), ("conts", 'Conts')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('instruction', 'conts')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        instruction: T.Any  #88 (line in Coconut source)
        conts: Conts  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction, conts,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction', 'conts'))  #88 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    Step: _coconut.typing.TypeAlias = Done | At  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_Step.__union_variants__ = (Done, At)  #85 (line in Coconut source)
    _coconut_union_Step.__union__ = _coconut_union_Step  #85 (line in Coconut source)
    Step = _coconut_union_Step  #85 (line in Coconut source)

class _Rest(_coconut.NamedTuple("_Rest", [("conts", 'Conts')])):  #91 (line in Coconut source)
    """What's left of a model, as what's to be done after its next instruction."""  #92 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('conts',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        conts: Conts  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    def __call__(self, x: T.Any) -> Measure[T.Any]:  #94 (line in Coconut source)
        return Measure(  #94 (line in Coconut source)
            Bind(Measure(Pure(x)), self))  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conts',))  #94 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def start(m: T.Any) -> Step:  #99 (line in Coconut source)
    return _coconut_tail_call_of(_advance)(asMeasure(m).action, None)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start)  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def resume(x: T.Any, conts: Conts) -> Step:  #102 (line in Coconut source)
    return _coconut_tail_call_of(_advance)(Pure(x), conts)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resume)  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _advance(action: T.Any, conts: Conts) -> Step:  #105 (line in Coconut source)
    while True:  #105 (line in Coconut source)
        _coconut_case_match_to_1 = action  #106 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #107 (line in Coconut source)
        if TYPE_CHECKING:  #107 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #107 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #107 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #107 (line in Coconut source)
            m = _coconut.unmatched  #107 (line in Coconut source)
            cont = _coconut.unmatched  #107 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #107 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #107 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2[0]  #107 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_2[1]  #107 (line in Coconut source)
                _coconut_case_match_check_1 = True  #107 (line in Coconut source)
        if _coconut_case_match_check_1:  #107 (line in Coconut source)
            m = _coconut_match_set_name_m  #107 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #107 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #107 (line in Coconut source)
            try:  #108 (line in Coconut source)
                _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #108 (line in Coconut source)
            except _coconut.NameError:  #108 (line in Coconut source)
                _coconut_tre_check_0 = False  #108 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #108 (line in Coconut source)
                (action, conts,) = (asMeasure(m).action, (cont, conts),)  #108 (line in Coconut source)
                continue  #108 (line in Coconut source)
            else:  #108 (line in Coconut source)
                return _coconut_tail_call_of(_advance)(asMeasure(m).action, (cont, conts))  #108 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #109 (line in Coconut source)
                assert not _coconut.isinstance(action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #109 (line in Coconut source)
                x = _coconut.unmatched  #109 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #109 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #109 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_case_match_check_1:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    assert _coconut.isinstance(action, Pure)  #109 (line in Coconut source)
                if conts is None:  #110 (line in Coconut source)
                    return Done(x)  #111 (line in Coconut source)
                func, others = conts  #112 (line in Coconut source)
                if not (_coconut.isinstance)(func, _Rest):  #113 (line in Coconut source)
                    try:  #114 (line in Coconut source)
                        _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #114 (line in Coconut source)
                    except _coconut.NameError:  #114 (line in Coconut source)
                        _coconut_tre_check_0 = False  #114 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #114 (line in Coconut source)
                        (action, conts,) = (asMeasure(func(x)).action, others,)  #114 (line in Coconut source)
                        continue  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        return _coconut_tail_call_of(_advance)(asMeasure(func(x)).action, others)  #114 (line in Coconut source)

                # (one after another, they'd be a stack of continuations that only call the next)
                inner = func.conts  #116 (line in Coconut source)
                try:  #117 (line in Coconut source)
                    _coconut_tre_check_0 = _advance is _coconut_recursive_func_0  #117 (line in Coconut source)
                except _coconut.NameError:  #117 (line in Coconut source)
                    _coconut_tre_check_0 = False  #117 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #117 (line in Coconut source)
                    (action, conts,) = (action, (  #117 (line in Coconut source)
                        others  #118 (line in Coconut source)
                        if inner is None  #119 (line in Coconut source)
                        else inner  #120 (line in Coconut source)
                        if others is None  #121 (line in Coconut source)
                        else (inner[0], (_Rest(inner[1]), others))),)  #122 (line in Coconut source)
                    continue  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    return _coconut_tail_call_of(_advance)(action, (  #117 (line in Coconut source)
                        others  #118 (line in Coconut source)
                        if inner is None  #119 (line in Coconut source)
                        else inner  #120 (line in Coconut source)
                        if others is None  #121 (line in Coconut source)
                        else (inner[0], (_Rest(inner[1]), others))))  #122 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                assert not _coconut.isinstance(action, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #124 (line in Coconut source)
            return At(action, conts)  #125 (line in Coconut source)
        return None  #105 (line in Coconut source)

_coconut_recursive_func_0 = _advance  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #105 (line in Coconut source)


def remaining(step: Step) -> Measure[T.Any]:  #128 (line in Coconut source)
    """What's left of a model, as one."""  #129 (line in Coconut source)
    _coconut_case_match_to_2 = step  #130 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #131 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #131 (line in Coconut source)
        x = _coconut.unmatched  #131 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Done):  #131 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Done and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Done, 'Done', 1)  #131 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #131 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #131 (line in Coconut source)
            _coconut_case_match_check_2 = True  #131 (line in Coconut source)
    if _coconut_case_match_check_2:  #131 (line in Coconut source)
        x = _coconut_match_set_name_x  #131 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #131 (line in Coconut source)
        return Measure(Pure(x))  #132 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #133 (line in Coconut source)
            _coconut_match_set_name_instruction = _coconut.unmatched  #133 (line in Coconut source)
            _coconut_match_set_name_conts = _coconut.unmatched  #133 (line in Coconut source)
            instruction = _coconut.unmatched  #133 (line in Coconut source)
            conts = _coconut.unmatched  #133 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, At):  #133 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is At and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, At, 'At', 2)  #133 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #133 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_match_temp_5[0]  #133 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_temp_5[1]  #133 (line in Coconut source)
                _coconut_case_match_check_2 = True  #133 (line in Coconut source)
        if _coconut_case_match_check_2:  #133 (line in Coconut source)
            instruction = _coconut_match_set_name_instruction  #133 (line in Coconut source)
            conts = _coconut_match_set_name_conts  #133 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #133 (line in Coconut source)
            return Measure(Bind(Measure(instruction), _Rest(conts)))  #134 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Done) or _coconut.isinstance(_coconut_case_match_to_2, At):  #130 (line in Coconut source)
                _coconut.match_already_handled()  #130 (line in Coconut source)
            else:  #130 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #130 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #130 (line in Coconut source)
            assert not _coconut.isinstance(step, (Done, At))  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(remaining)  #128 (line in Coconut source)


def again(  #137 (line in Coconut source)
    instruction: T.Any,  #138 (line in Coconut source)
    conts: Conts,  #139 (line in Coconut source)
    func: _coconut.typing.Callable[[Step], Measure[T.Any]]  #140 (line in Coconut source)
    ) -> Measure[T.Any]:  #141 (line in Coconut source)
    """Leaves an instruction to whatever runs the result, and goes on with func."""  #142 (line in Coconut source)
    return Measure(Bind(Measure(instruction), lambda x: func(resume(x, conts))))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(again)  #137 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def byChance(instruction: T.Any, u: float) -> T.Any:  #146 (line in Coconut source)
        """What an instruction gives for a number between 0 and 1 that's chosen at random."""  #146 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #146 (line in Coconut source)
            if _coconut.isinstance(instruction, Random) or _coconut.isinstance(instruction, Count) or _coconut.isinstance(instruction, Draw) or _coconut.isinstance(instruction, Choice):  #146 (line in Coconut source)
                pass  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                _coconut.match_must_be_total(instruction)  #146 (line in Coconut source)
        if _coconut.isinstance(instruction, Random):  #149 (line in Coconut source)
            return u  #149 (line in Coconut source)
        if _coconut.isinstance(instruction, Count):  #150 (line in Coconut source)
            _coconut_case_dist_0 = instruction.dist  #150 (line in Coconut source)
            return _discrete_quantile(_coconut_case_dist_0, u, 0, 0.0)  #150 (line in Coconut source)
        if _coconut.isinstance(instruction, Draw):  #151 (line in Coconut source)
            _coconut_case_dist_1 = instruction.dist  #151 (line in Coconut source)
            return quantile(_coconut_case_dist_1, u)  #151 (line in Coconut source)
        if _coconut.isinstance(instruction, Choice):  #152 (line in Coconut source)
            values = instruction.values  #152 (line in Coconut source)
            ps = instruction.probabilities  #152 (line in Coconut source)
            return values[pick(ps, u)]  #152 (line in Coconut source)


        raise _coconut.NotImplementedError  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('1 instruction, u', {"instruction": 'T.Any', "u": 'float', "return": 'T.Any'})  #146 (line in Coconut source)
    def byChance(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        """What an instruction gives for a number between 0 and 1 that's chosen at random."""  #146 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Random):  #149 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Random and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Random, 'Random', 0)  #149 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_7  #149 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                u = _coconut_match_set_name_u  #149 (line in Coconut source)

                return u  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Count):  #150 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Count and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Count, 'Count', 1)  #150 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_10  #150 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_dist = _coconut_match_temp_11[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                dist = _coconut_match_set_name_dist  #150 (line in Coconut source)
                u = _coconut_match_set_name_u  #150 (line in Coconut source)

                return _coconut_tail_call_of(_discrete_quantile)(dist, u, 0, 0.0)  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #151 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Draw):  #151 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Draw and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Draw, 'Draw', 1)  #151 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_13  #151 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_dist = _coconut_match_temp_14[0]  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                dist = _coconut_match_set_name_dist  #151 (line in Coconut source)
                u = _coconut_match_set_name_u  #151 (line in Coconut source)

                return _coconut_tail_call_of(quantile)(dist, u)  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Choice):  #152 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Choice and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, Choice, 'Choice', 2)  #152 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_16  #152 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_values = _coconut_match_temp_17[0]  #152 (line in Coconut source)
                        _coconut_match_set_name_ps = _coconut_match_temp_17[1]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                values = _coconut_match_set_name_values  #152 (line in Coconut source)
                ps = _coconut_match_set_name_ps  #152 (line in Coconut source)
                u = _coconut_match_set_name_u  #152 (line in Coconut source)

                return values[pick(ps, u)]  #152 (line in Coconut source)



        if _coconut_match_check_0 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def byChance', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




def pick(ps: _coconut.typing.Sequence[float], u: float) -> int:  #155 (line in Coconut source)
    """The index that a number from 0 to 1 is for."""  #156 (line in Coconut source)
    sums = [*_accumulate(ps),]  #157 (line in Coconut source)
    return min(_bisect_right(sums, u * sums[-1]), len(ps) - 1)  #158 (line in Coconut source)


#: how much of a discrete distribution is left out where there's no end to it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick)  #155 (line in Coconut source)


_negligible = 1e-15  #162 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _discrete_quantile(dist: T.Any, u: float, n: int, before: float) -> int:  #165 (line in Coconut source)
    while True:  #165 (line in Coconut source)
        upto = before + probability(dist, n)  #166 (line in Coconut source)
        if u < upto or upto > 1 - _negligible:  #169 (line in Coconut source)
            return n  #169 (line in Coconut source)
        try:  #170 (line in Coconut source)
            _coconut_tre_check_0 = _discrete_quantile is _coconut_recursive_func_1  #170 (line in Coconut source)
        except _coconut.NameError:  #170 (line in Coconut source)
            _coconut_tre_check_0 = False  #170 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #170 (line in Coconut source)
            (dist, u, n, before,) = (dist, u, n + 1, upto,)  #170 (line in Coconut source)
            continue  #170 (line in Coconut source)
        else:  #170 (line in Coconut source)
            return _coconut_tail_call_of(_discrete_quantile)(dist, u, n + 1, upto)  #170 (line in Coconut source)
        return None  #165 (line in Coconut source)


_coconut_recursive_func_1 = _discrete_quantile  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discrete_quantile)  #165 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def outcomes(dist: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, float])]:  #174 (line in Coconut source)
    """The values of a discrete distribution, until the rest hardly ever happen."""  #175 (line in Coconut source)

    def next_(state: (_coconut.typing.Tuple[int, float])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, float]), (_coconut.typing.Tuple[int, float])])]:  #177 (line in Coconut source)
        n, before = state  #178 (line in Coconut source)
        if before > 1 - _negligible:  #179 (line in Coconut source)
            return None  #180 (line in Coconut source)
        p = probability(dist, n)  #181 (line in Coconut source)
        return ((n, p), (n + 1, before + p))  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "float": lambda: float})  #177 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(next_, (0, 0.0))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcomes)  #174 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "Instruction",  #188 (line in Coconut source)
    "Random",  #189 (line in Coconut source)
    "Draw",  #190 (line in Coconut source)
    "Choice",  #191 (line in Coconut source)
    "Score",  #192 (line in Coconut source)
    "Lift",  #193 (line in Coconut source)
    "Measure",  #194 (line in Coconut source)
    "Distribution",  #195 (line in Coconut source)
    "asMeasure",  #196 (line in Coconut source)
    "Conts",  #197 (line in Coconut source)
    "Step",  #198 (line in Coconut source)
    "Done",  #199 (line in Coconut source)
    "At",  #200 (line in Coconut source)
    "start",  #201 (line in Coconut source)
    "resume",  #202 (line in Coconut source)
    "remaining",  #203 (line in Coconut source)
    "again",  #204 (line in Coconut source)
    "byChance",  #205 (line in Coconut source)
    "pick",  #206 (line in Coconut source)
    "outcomes"]  #207 (line in Coconut source)
