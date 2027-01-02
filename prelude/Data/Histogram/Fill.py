#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1520e32

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Histogram/Fill.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Histogram.Fill: what histograms are made with. A builder takes values, and
gives something in the end, which can be many histograms at once:

    from prelude.Data.Histogram.Fill import *
    from prelude.Data.Histogram.Fill import operator <<-, operator <<?

    ages = mkSimple(binI(0, 99)) <<- .age              # what to count
    adults = ages <<? (.age ..> (. >= 18))             # which ones
    both = joinHBuilder([ages, adults])                # everything in one pass
    fillBuilder(both, people)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.foldable import _replaced  #17 (line in Coconut source)
from prelude.base.foldable import mapM_  #17 (line in Coconut source)
from prelude.base.foldable import sequenceA  #17 (line in Coconut source)
from prelude.base.foldable import toList  #17 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Control.Monad import when  #21 (line in Coconut source)
import prelude.Data.Histogram.Bin as _Bin  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Histogram.Bin")  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Histogram.Bin import *  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Histogram.Bin import Bin  #24 (line in Coconut source)
from prelude.Data.Histogram.Generic import Histogram  #25 (line in Coconut source)
from prelude.Data.Histogram.ST import MHistogram  #26 (line in Coconut source)


# Builders:


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_HBuilderM(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_0]):  #32 (line in Coconut source)
        __match_args__ = ('hbInput', 'hbOutput')  #32 (line in Coconut source)
        def __new__(cls, hbInput: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]', hbOutput: 'T.Any') -> 'HBuilderM[_coconut.typing.Any, _coconut_typevar_A_0, _coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def hbInput(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def hbOutput(self) -> 'T.Any':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_HBuilderM(_coconut.NamedTuple("HBuilderM", [("hbInput", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'), ("hbOutput", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class HBuilderM(_coconut_data_fields_HBuilderM[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_0]):  #32 (line in Coconut source)
    """
    data HBuilderM m a b = HBuilderM {hbInput :: a -> m (), hbOutput :: m b}
    -- a builder in a monad, that has been started. Functor, Applicative,
    --  Semigroup, and Monoid, by what they give in the end.
    """  #37 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('hbInput', 'hbOutput')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        hbInput: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #32 (line in Coconut source)
        hbOutput: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hbInput, hbOutput,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __fmap__(self, f: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> HBuilderM[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_C_0]:  #39 (line in Coconut source)
        return HBuilderM(self.hbInput, fmap(f, self.hbOutput))  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __pure__(x: T.Any) -> HBuilderM[T.Any, T.Any, T.Any]:  #43 (line in Coconut source)
        return HBuilderM((lambda _: pure(())), pure(x))  #44 (line in Coconut source)


    def __ap__(self, other: HBuilderM[T.Any, T.Any, T.Any]) -> HBuilderM[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #46 (line in Coconut source)
        return HBuilderM(  #47 (line in Coconut source)
            (lambda x: mapM_(lambda f: T.cast(T.Any, f)(x), (self.hbInput, other.hbInput))),  #48 (line in Coconut source)
            liftA2(lambda f, x: T.cast(T.Any, f)(x), self.hbOutput, other.hbOutput))  #49 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __mappend__(  #52 (line in Coconut source)
        self,  #53 (line in Coconut source)
        other: HBuilderM[T.Any, T.Any, T.Any]  #54 (line in Coconut source)
        ) -> HBuilderM[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __mempty__() -> HBuilderM[T.Any, T.Any, T.Any]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(HBuilderM.__pure__)(mempty)  #59 (line in Coconut source)


    def __modifyIn__(self, f: _coconut.typing.Callable[[_coconut_typevar_C_1], _coconut_typevar_A_0]) -> HBuilderM[_coconut_typevar_M_0, _coconut_typevar_C_1, _coconut_typevar_B_0]:  #61 (line in Coconut source)
        return HBuilderM(_coconut_base_compose(f, (self.hbInput, 0, False)), self.hbOutput)  #62 (line in Coconut source)


    def __addCut__(self, p: _coconut.typing.Callable[[_coconut_typevar_A_0], bool]) -> HBuilderM[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_0]:  #64 (line in Coconut source)
        return HBuilderM((lambda x: when(p(x), self.hbInput(x))), self.hbOutput)  #65 (line in Coconut source)


    def __fromContainer__(self, items: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[_coconut_typevar_A_0]]) -> HBuilderM[_coconut_typevar_M_0, T.Any, _coconut_typevar_B_0]:  #67 (line in Coconut source)
        return HBuilderM((lambda xs: mapM_(self.hbInput, items(xs))), self.hbOutput)  #68 (line in Coconut source)


    #: a builder that has been started: where values go, and what gives the result

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hbInput', 'hbOutput'))  #68 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    _Started = _coconut.TypeAliasType("_Started", '(_coconut.typing.Tuple[_coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], _coconut.typing.Callable[[], _coconut_typevar_B_1]])', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _Started = _coconut_type_alias('_Started', '(_coconut.typing.Tuple[_coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], _coconut.typing.Callable[[], _coconut_typevar_B_1]])', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1,))  #72 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #99 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields_HBuilder(_coconut.typing.Tuple['_coconut.typing.Callable[[], _Started[_coconut_typevar_A_2, _coconut_typevar_B_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_2]):  #75 (line in Coconut source)
        __match_args__ = ('start',)  #75 (line in Coconut source)
        def __new__(cls, start: '_coconut.typing.Callable[[], _Started[_coconut_typevar_A_2, _coconut_typevar_B_2]]'):  #75 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def start(self) -> '_coconut.typing.Callable[[], _Started[_coconut_typevar_A_2, _coconut_typevar_B_2]]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields_HBuilder(_coconut.NamedTuple("HBuilder", [("start", '_coconut.typing.Callable[[], _Started[_coconut_typevar_A_2, _coconut_typevar_B_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_2]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class HBuilder(_coconut_data_fields_HBuilder[_coconut_typevar_A_2, _coconut_typevar_B_2], _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_2]):  #75 (line in Coconut source)
    """
    newtype HBuilder a b = HBuilder (forall m. PrimMonad m => m (HBuilderM m a b))
    -- a builder that can be used any number of times. (Here it's a function
    --  that gives another one, to put a value in, and one that gives the
    --  result: they can change what's theirs, so that filling is fast.)
    """  #81 (line in Coconut source)

    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('start',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        start: _coconut.typing.Callable[[], _Started[_coconut_typevar_A_2, _coconut_typevar_B_2]]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

    @_coconut_tco  #83 (line in Coconut source)
    def __fmap__(self, f: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_2]) -> HBuilder[_coconut_typevar_A_2, _coconut_typevar_C_2]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(_changed)(self, lambda put, get: (put, _coconut_base_compose(get, (f, 0, False))))  #84 (line in Coconut source)


    @staticmethod  #86 (line in Coconut source)
    def __pure__(x: T.Any) -> HBuilder[T.Any, T.Any]:  #87 (line in Coconut source)
        return HBuilder(lambda: (const(None), lambda: x))  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __ap__(self, other: HBuilder[T.Any, T.Any]) -> HBuilder[_coconut_typevar_A_2, T.Any]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(joinHBuilder([T.cast(T.Any, self), other]).__fmap__)(_apply_first)  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __mappend__(self, other: HBuilder[T.Any, T.Any]) -> HBuilder[_coconut_typevar_A_2, T.Any]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #94 (line in Coconut source)


    @staticmethod  #96 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def __mempty__() -> HBuilder[T.Any, T.Any]:  #97 (line in Coconut source)
        return _coconut_tail_call_of(HBuilder.__pure__)(mempty)  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __modifyIn__(self, f: _coconut.typing.Callable[[_coconut_typevar_C_3], _coconut_typevar_A_2]) -> HBuilder[_coconut_typevar_C_3, _coconut_typevar_B_2]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(_changed)(self, lambda put, get: (lambda x: put(f(x)), get))  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __addCut__(self, p: _coconut.typing.Callable[[_coconut_typevar_A_2], bool]) -> HBuilder[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_changed)(self, lambda put, get: (lambda x: put(x) if p(x) else None, get))  #103 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __fromContainer__(self, items: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[_coconut_typevar_A_2]]) -> HBuilder[T.Any, _coconut_typevar_B_2]:  #105 (line in Coconut source)
        return _coconut_tail_call_of(_changed)(self, lambda put, get: (lambda xs: consume(map(put, items(xs))), get))  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def _apply_first(both: T.Any) -> T.Any:  #109 (line in Coconut source)
    return _coconut_tail_call_of(both[0])(both[1])  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_first)  #109 (line in Coconut source)


def _changed(  #112 (line in Coconut source)
    h: HBuilder[T.Any, T.Any],  #113 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #114 (line in Coconut source)
    ) -> HBuilder[T.Any, T.Any]:  #115 (line in Coconut source)
    return HBuilder(lambda: f(*h.start()))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #112 (line in Coconut source)


def _started_all(hs: _coconut.typing.Sequence[HBuilder[T.Any, T.Any]]) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]):  #119 (line in Coconut source)
    """Where values go, and what gives the results, for several builders."""  #120 (line in Coconut source)
    _coconut_where_found_0 = [h.start() for h in hs]  #122 (line in Coconut source)


    return ([put for put, _ in _coconut_where_found_0], [get for _, get in _coconut_where_found_0])  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started_all)  #119 (line in Coconut source)


_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def modifyOut(f: _coconut.typing.Callable[[T.Any], _coconut_typevar_C_4], h: T.Any) -> T.Any:  #125 (line in Coconut source)
    """
    class HistBuilder h where
        modifyOut     :: (b -> b') -> h a b -> h a b'
        modifyIn      :: (a' -> a) -> h a b -> h a' b
        fromContainer :: (forall m. Monad m => (a -> m ()) -> f a -> m ()) -> h a b -> h (f a) b
        addCut        :: (a -> Bool) -> h a b -> h a b
    -- for HBuilder and HBuilderM
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(f, h)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyOut)  #125 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def modifyIn(f: _coconut.typing.Callable[[T.Any], T.Any], h: T.Any) -> T.Any:  #137 (line in Coconut source)
    """
    modifyIn :: HistBuilder h => (a' -> a) -> h a b -> h a' b
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(method(h, "__modifyIn__"))(f)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyIn)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def fromContainer(items: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], h: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    fromContainer :: HistBuilder h => (forall m. Monad m => (a -> m ()) -> f a -> m ()) -> h a b -> h (f a) b
    -- puts in everything that's in a value, which the function gives (where
    --  Haskell's is one like mapM_)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(method(h, "__fromContainer__"))(items)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromContainer)  #144 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def addCut(p: _coconut.typing.Callable[[T.Any], bool], h: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    addCut :: HistBuilder h => (a -> Bool) -> h a b -> h a b
    -- leaves out the values that p is False for
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(method(h, "__addCut__"))(p)  #158 (line in Coconut source)


# infixl 5 <<-, <<-|, <<?, <<-$
# infixr 4 -<<


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addCut)  #153 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _coconut_op_U3c_U3c_U2d(h: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #170 (line in Coconut source)
    """
    (<<-) :: HistBuilder h => h a b -> (a' -> a) -> h a' b
    -- modifyIn, with the builder first
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(modifyIn)(f, h)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2d)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _coconut_op_U3c_U3c_U2d_U7c(h: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #178 (line in Coconut source)
    """
    (<<-|) :: (HistBuilder h, Foldable f) => h a b -> (a' -> f a) -> h a' b
    -- puts in every value of those that f gives
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(fromContainer)(_coconut_base_compose(f, (toList, 0, False)), h)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2d_U7c)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _coconut_op_U3c_U3c_U3f(h: T.Any, p: _coconut.typing.Callable[[T.Any], bool]) -> T.Any:  #186 (line in Coconut source)
    """
    (<<?) :: HistBuilder h => h a b -> (a -> Bool) -> h a b
    -- addCut, with the builder first
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(addCut)(p, h)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U3f)  #186 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _coconut_op_U3c_U3c_U2d_U24(h: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #194 (line in Coconut source)
    """
    (<<-$) :: h a b -> (h a b -> h a' b) -> h a' b
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(f)(h)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3c_U2d_U24)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _coconut_op_U2d_U3c_U3c(f: _coconut.typing.Callable[[T.Any], T.Any], h: T.Any) -> T.Any:  #201 (line in Coconut source)
    """
    (-<<) :: HistBuilder h => (b -> b') -> h a b -> h a b'
    -- modifyOut. (Coconut's operators go from left to right, but that makes no
    --  difference in f -<< h <<- g.)
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(modifyOut)(f, h)  #207 (line in Coconut source)


# Using them in a monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3c_U3c)  #201 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def feedOne(h: HBuilderM[T.Any, _coconut_typevar_A_3, T.Any], x: _coconut_typevar_A_3) -> T.Any:  #213 (line in Coconut source)
    """
    feedOne :: HBuilderM m a b -> a -> m ()
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(h.hbInput)(x)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedOne)  #213 (line in Coconut source)


def freezeHBuilderM(h: HBuilderM[T.Any, T.Any, T.Any]) -> T.Any:  #220 (line in Coconut source)
    """
    freezeHBuilderM :: HBuilderM m a b -> m b
    -- the result so far. More can be put in after it.
    """  #224 (line in Coconut source)
    return h.hbOutput  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeHBuilderM)  #220 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def toHBuilderIO(h: HBuilder[_coconut_typevar_A_4, _coconut_typevar_B_3]) -> IO[HBuilderM[IO, _coconut_typevar_A_4, _coconut_typevar_B_3]]:  #228 (line in Coconut source)
    """
    toHBuilderIO :: HBuilder a b -> IO (HBuilderM IO a b)
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _in_io(*h.start()))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHBuilderIO)  #228 (line in Coconut source)


def _in_io(put: _coconut.typing.Callable[[T.Any], T.Any], get: _coconut.typing.Callable[[], T.Any]) -> HBuilderM[IO, T.Any, T.Any]:  #235 (line in Coconut source)
    return HBuilderM((lambda x: IO(lambda: _done(put(x)))), IO(get))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_io)  #235 (line in Coconut source)


def _done(_: T.Any) -> Unit:  #239 (line in Coconut source)
    return ()  #239 (line in Coconut source)


#: toHBuilderST :: HBuilder a b -> ST s (HBuilderM (ST s) a b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #239 (line in Coconut source)


toHBuilderST = toHBuilderIO  #243 (line in Coconut source)
#: toHBuilderM :: PrimMonad m => HBuilder a b -> m (HBuilderM m a b)  -- (in IO, which is ST too)
toHBuilderM = toHBuilderIO  #245 (line in Coconut source)


# Histograms:


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", bound='Bin', infer_variance=True)  #251 (line in Coconut source)

def mkSimple(binning: _coconut_typevar_B_4) -> HBuilder[T.Any, Histogram[_coconut_typevar_B_4, int]]:  #251 (line in Coconut source)
    """
    mkSimple :: (Bin bin, Unbox val, Num val) => bin -> HBuilder (BinValue bin) (Histogram bin val)
    -- counts how many values are in each bin
    """  #255 (line in Coconut source)

    def start():  #257 (line in Coconut source)
        h = MHistogram(0, binning)  #258 (line in Coconut source)
        return (lambda x: h.put(x, (_coconut.operator.add), 1)), h.frozen  #259 (line in Coconut source)


    return HBuilder(start)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSimple)  #251 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", bound='Bin', infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def mkWeighted(binning: _coconut_typevar_B_5) -> HBuilder[(_coconut.typing.Tuple[T.Any, T.Any]), Histogram[_coconut_typevar_B_5, T.Any]]:  #264 (line in Coconut source)
    """
    mkWeighted :: (Bin bin, Unbox val, Num val) => bin -> HBuilder (BinValue bin, val) (Histogram bin val)
    -- adds up the weights of the values in each bin, from pairs of both
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(mkFoldBuilder)(binning, 0, (_coconut.operator.add))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWeighted)  #264 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", bound='Bin', infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def mkMonoidal(  #272 (line in Coconut source)
    binning: _coconut_typevar_B_6,  #273 (line in Coconut source)
    zero: T.Any=mempty  #274 (line in Coconut source)
    ) -> HBuilder[(_coconut.typing.Tuple[T.Any, T.Any]), Histogram[_coconut_typevar_B_6, T.Any]]:  #275 (line in Coconut source)
    """
    mkMonoidal :: (Bin bin, Unbox val, Monoid val) => bin -> HBuilder (BinValue bin, val) (Histogram bin val)
    -- joins what comes with the values in each bin. Those that nothing comes
    --  to hold mempty, unless zero is given.
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(mkFoldBuilder)(binning, zero, mappend)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMonoidal)  #272 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", bound='Bin', infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #284 (line in Coconut source)

def mkFoldBuilder(  #284 (line in Coconut source)
    binning: _coconut_typevar_B_7,  #285 (line in Coconut source)
    zero: _coconut_typevar_V_0,  #286 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_V_0, _coconut_typevar_W_0], _coconut_typevar_V_0]  #287 (line in Coconut source)
    ) -> HBuilder[(_coconut.typing.Tuple[T.Any, _coconut_typevar_W_0]), Histogram[_coconut_typevar_B_7, _coconut_typevar_V_0]]:  #288 (line in Coconut source)
    """
    mkFoldBuilder :: (Bin bin, Unbox val) => bin -> val -> (val -> a -> val) -> HBuilder (BinValue bin, a) (Histogram bin val)
    -- folds what comes with the values in each bin
    """  #292 (line in Coconut source)

    def start():  #294 (line in Coconut source)
        h = MHistogram(zero, binning)  #295 (line in Coconut source)
        @_coconut_tco  #296 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #296 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #296 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #296 (line in Coconut source)
                x = _coconut.unmatched  #296 (line in Coconut source)
                y = _coconut.unmatched  #296 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #296 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #296 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #296 (line in Coconut source)
            if _coconut_match_kwargs:  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
            x = _coconut_match_set_name_x  #296 (line in Coconut source)
            y = _coconut_match_set_name_y  #296 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #296 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
            return _coconut_tail_call_of(h.put)(x, f, y)  #296 (line in Coconut source)

        return (_coconut_lambda_0), h.frozen  #296 (line in Coconut source)


    return HBuilder(start)  #298 (line in Coconut source)


# (these are for any type of vectors in Haskell, and there's only one here)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFoldBuilder)  #284 (line in Coconut source)


mkSimpleG = mkSimple  #302 (line in Coconut source)
mkWeightedG = mkWeighted  #303 (line in Coconut source)
mkMonoidalG = mkMonoidal  #304 (line in Coconut source)
mkFoldBuilderG = mkFoldBuilder  #305 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #308 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #308 (line in Coconut source)

def mkFolder(init: _coconut_typevar_B_8, f: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_8], _coconut_typevar_B_8]) -> HBuilder[_coconut_typevar_A_5, _coconut_typevar_B_8]:  #308 (line in Coconut source)
    """
    mkFolder :: b -> (a -> b -> b) -> HBuilder a b
    -- a fold, which isn't a histogram at all
    """  #312 (line in Coconut source)

    def start():  #314 (line in Coconut source)
        acc = [init,]  #315 (line in Coconut source)

        def put(x):  #317 (line in Coconut source)
            acc[0] = f(x, acc[0])  # NOQA (only this builder sees it)  #318 (line in Coconut source)


        return put, lambda: acc[0]  #320 (line in Coconut source)


    return HBuilder(start)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFolder)  #308 (line in Coconut source)


def mkStatefulBuilder(  #325 (line in Coconut source)
    put: _coconut.typing.Callable[[T.Any], T.Any],  #326 (line in Coconut source)
    get: T.Any  #327 (line in Coconut source)
    ) -> HBuilderM[T.Any, T.Any, T.Any]:  #328 (line in Coconut source)
    """
    mkStatefulBuilder :: (a -> m ()) -> m b -> HBuilderM m a b
    """  #331 (line in Coconut source)
    return HBuilderM(put, get)  #332 (line in Coconut source)


# Filling:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStatefulBuilder)  #325 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #338 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def fillBuilder(h: HBuilder[_coconut_typevar_A_6, _coconut_typevar_B_9], xs: T.Any) -> _coconut_typevar_B_9:  #338 (line in Coconut source)
    """
    fillBuilder :: Foldable f => HBuilder a b -> f a -> b
    """  #341 (line in Coconut source)
    put, get = h.start()  #342 (line in Coconut source)
    (  #343 (line in Coconut source)
        (consume)(  #347 (line in Coconut source)
        (map)(put,  #346 (line in Coconut source)
        (toList)(xs))))  #345 (line in Coconut source)
    return _coconut_tail_call_of(get)()  #349 (line in Coconut source)


#: fillBuilderVec :: Vector v a => HBuilder a b -> v a -> b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBuilder)  #338 (line in Coconut source)


fillBuilderVec = fillBuilder  #353 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #356 (line in Coconut source)

def forceInt(h: Histogram[_coconut_typevar_B_10, int]) -> Histogram[_coconut_typevar_B_10, int]:  #356 (line in Coconut source)
    """
    forceInt :: Histogram v bin Int -> Histogram v bin Int
    """  #359 (line in Coconut source)
    return h  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceInt)  #356 (line in Coconut source)


_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #363 (line in Coconut source)

def forceDouble(h: Histogram[_coconut_typevar_B_11, float]) -> Histogram[_coconut_typevar_B_11, float]:  #363 (line in Coconut source)
    """
    forceDouble :: Histogram v bin Double -> Histogram v bin Double
    """  #366 (line in Coconut source)
    return h  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceDouble)  #363 (line in Coconut source)


_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #370 (line in Coconut source)

def forceFloat(h: Histogram[_coconut_typevar_B_12, float]) -> Histogram[_coconut_typevar_B_12, float]:  #370 (line in Coconut source)
    """
    forceFloat :: Histogram v bin Float -> Histogram v bin Float
    """  #373 (line in Coconut source)
    return h  #374 (line in Coconut source)


# Several at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceFloat)  #370 (line in Coconut source)


def joinHBuilder(hs: T.Any) -> HBuilder[T.Any, T.Any]:  #380 (line in Coconut source)
    """
    joinHBuilder :: Traversable f => f (HBuilder a b) -> HBuilder a (f b)
    -- puts each value into all of them
    """  #384 (line in Coconut source)

    def start():  #386 (line in Coconut source)
        puts, gets = _started_all(list(toList(hs)))  #387 (line in Coconut source)
        return (lambda x: consume((put(x) for put in puts))), lambda: _replaced(  #388 (line in Coconut source)
            hs, [get() for get in gets])  #389 (line in Coconut source)


    return HBuilder(start)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinHBuilder)  #380 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def joinHBuilderM(hs: T.Any) -> HBuilderM[T.Any, T.Any, T.Any]:  #395 (line in Coconut source)
    """
    joinHBuilderM :: (Traversable f, Monad m) => f (HBuilderM m a b) -> HBuilderM m a (f b)
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(hs)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinHBuilderM)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def treeHBuilder(fs: T.Any, h: HBuilder[T.Any, T.Any]) -> HBuilder[T.Any, T.Any]:  #402 (line in Coconut source)
    """
    treeHBuilder :: Traversable f => f (HBuilder a b -> HBuilder a' b') -> HBuilder a b -> HBuilder a' (f b')
    -- what each function makes of a builder, joined
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(joinHBuilder)(fmap(lambda f: f(h), fs))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeHBuilder)  #402 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def treeHBuilderM(  #410 (line in Coconut source)
    fs: T.Any,  #411 (line in Coconut source)
    h: HBuilderM[T.Any, T.Any, T.Any]  #412 (line in Coconut source)
    ) -> HBuilderM[T.Any, T.Any, T.Any]:  #413 (line in Coconut source)
    """
    treeHBuilderM :: (Monad m, Traversable f) => f (HBuilderM m a b -> HBuilderM m a' b') -> HBuilderM m a b -> HBuilderM m a' (f b')
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(lambda f: f(h), fs)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeHBuilderM)  #410 (line in Coconut source)


__all__ = [  #420 (line in Coconut source)
    "modifyOut",  #421 (line in Coconut source)
    "modifyIn",  #422 (line in Coconut source)
    "fromContainer",  #423 (line in Coconut source)
    "addCut", "_coconut_op_U3c_U3c_U2d", "_coconut_op_U3c_U3c_U2d_U7c", "_coconut_op_U3c_U3c_U3f", "_coconut_op_U3c_U3c_U2d_U24", "_coconut_op_U2d_U3c_U3c",  #424 (line in Coconut source)
    "HBuilderM",  #430 (line in Coconut source)
    "feedOne",  #431 (line in Coconut source)
    "freezeHBuilderM",  #432 (line in Coconut source)
    "HBuilder",  #433 (line in Coconut source)
    "toHBuilderST",  #434 (line in Coconut source)
    "toHBuilderIO",  #435 (line in Coconut source)
    "toHBuilderM",  #436 (line in Coconut source)
    "mkSimple",  #437 (line in Coconut source)
    "mkWeighted",  #438 (line in Coconut source)
    "mkMonoidal",  #439 (line in Coconut source)
    "mkFoldBuilder",  #440 (line in Coconut source)
    "mkSimpleG",  #441 (line in Coconut source)
    "mkWeightedG",  #442 (line in Coconut source)
    "mkMonoidalG",  #443 (line in Coconut source)
    "mkFoldBuilderG",  #444 (line in Coconut source)
    "mkFolder",  #445 (line in Coconut source)
    "mkStatefulBuilder",  #446 (line in Coconut source)
    "fillBuilder",  #447 (line in Coconut source)
    "fillBuilderVec",  #448 (line in Coconut source)
    "forceInt",  #449 (line in Coconut source)
    "forceDouble",  #450 (line in Coconut source)
    "forceFloat",  #451 (line in Coconut source)
    "joinHBuilder",  #452 (line in Coconut source)
    "joinHBuilderM",  #453 (line in Coconut source)
    "treeHBuilderM",  #454 (line in Coconut source)
    "treeHBuilder"]  #455 (line in Coconut source)
__all__.extend(_Bin.__all__)  # NOQA (re-exported; pyright reads this form)  #457 (line in Coconut source)
