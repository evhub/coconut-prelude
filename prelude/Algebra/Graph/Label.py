#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87d2ab75

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Algebra/Graph/Label.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Label (from the algebraic-graphs package): labels for the
edges of Algebra.Graph.Labelled's graphs.

A label is a Semiring: <+> puts together the labels of two edges between the
same vertices (it's mappend, whose mempty, or zero, means that there's no
edge), and <.> the labels of two edges one after the other, whose one is the
label of a path that goes nowhere. If it has a star too, then the closure of
a graph finds the label of all of the paths between any two vertices:

    Distance          the length of the shortest path
    Capacity          the greatest capacity of any path
    Count             the number of paths
    Any               whether there's a path
    Label             a regular expression of the paths
    PowerSet, Minimum all of the paths, or the least of them
    Optimum           the best paths by one label, with another one of those

These are instances of Data.Semiring's classes, whose plus is <+>.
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.classes import asTypeOf  #24 (line in Coconut source)
from prelude.base.classes import mappend  #24 (line in Coconut source)
from prelude.base.classes import mempty  #24 (line in Coconut source)
from prelude.base.deriving import deriving  #25 (line in Coconut source)
from prelude.base.deriving import Ord  #25 (line in Coconut source)
from prelude.base.instances import instance  #26 (line in Coconut source)
from prelude.base.newtype import Newtype  #27 (line in Coconut source)
from prelude.base.show import showParen  #28 (line in Coconut source)
from prelude.base.show import showsPrec  #28 (line in Coconut source)
from prelude.base.show import showString  #28 (line in Coconut source)
from prelude.base.show import show  #28 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)
from prelude.Data.Monoid import Any  #30 (line in Coconut source)
from prelude.Data.Semiring import one  #31 (line in Coconut source)
from prelude.Data.Semiring import plus  #31 (line in Coconut source)
from prelude.Data.Semiring import times  #31 (line in Coconut source)
from prelude.Data.Sequence import Seq  #32 (line in Coconut source)
from prelude.Data.Star import star  #33 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #40 (line in Coconut source)
    """(<+>) :: Semigroup a => a -> a -> a -- mappend"""  #41 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(x, y)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #40 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #45 (line in Coconut source)
    """(<.>) :: Semiring a => a -> a -> a -- times"""  #46 (line in Coconut source)
    return _coconut_tail_call_of(times)(x, y)  #47 (line in Coconut source)


#: zero :: Monoid a => a -- mempty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #45 (line in Coconut source)


zero: T.Any = mempty  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


class _Semiring():  #54 (line in Coconut source)
    """What a Monoid needs to be one of Data.Semiring's too."""  #55 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of(mappend)(self, other)  #58 (line in Coconut source)


    @_coconut_tco  # type: ignore  #60 (line in Coconut source)
    def __zero__(self) -> T.Any:  # type: ignore  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.__mempty__)()  # type: ignore  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #60 (line in Coconut source)

@instance(Any)  #63 (line in Coconut source)
class _SemiringAny():  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __plus__(self: T.Any, other: Any) -> Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(mappend)(self, other)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __times__(self: T.Any, other: Any) -> Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Any)(self.getAny and other.getAny)  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __zero__() -> Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Any)(False)  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __one__() -> Any:  #73 (line in Coconut source)
        return _coconut_tail_call_of(Any)(True)  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __star__() -> Any:  #76 (line in Coconut source)
        return _coconut_tail_call_of(Any)(True)  #76 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #76 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.data_ops, _coconut.data_own.lt, _coconut.typing.Tuple['_coconut.typing.Optional[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #80 (line in Coconut source)
        __match_args__ = ('finite',)  #80 (line in Coconut source)
        def __new__(cls, finite: '_coconut.typing.Optional[_coconut_typevar_A_2]'):  #80 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def finite(self) -> '_coconut.typing.Optional[_coconut_typevar_A_2]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.NamedTuple("NonNegative", [("finite", '_coconut.typing.Optional[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
@derive_data_methods  #79 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #80 (line in Coconut source)
    """
    data NonNegative a -- a number that's at least 0, or infinite (where finite is None)
    """  #83 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('finite',)  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        finite: _coconut.typing.Optional[_coconut_typevar_A_2]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (finite,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __show__(self) -> str:  #84 (line in Coconut source)
        if self.finite is None:  #84 (line in Coconut source)
            return "infinite"  #84 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.finite)  #84 (line in Coconut source)


    def __lt__(self, other: tuple) -> bool:  #86 (line in Coconut source)
        return _amount(self) < _amount(other)  #86 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #88 (line in Coconut source)
    def __add__(self, other: T.Any) -> NonNegative[T.Any]:  # type: ignore[override]  #88 (line in Coconut source)
        return _coconut_tail_call_of(_lifted)((_coconut.operator.add), self, other)  # type: ignore[override]  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __radd__(self, other: T.Any) -> NonNegative[T.Any]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_lifted)((_coconut.operator.add), self, other)  #90 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #92 (line in Coconut source)
    def __mul__(self, other: T.Any) -> NonNegative[T.Any]:  # type: ignore[override]  #92 (line in Coconut source)
        # (0 times infinity is 0)
        if 0 in (self.finite, _nonnegative(other).finite):  #96 (line in Coconut source)
            return _coconut_tail_call_of(unsafeFinite)(0)  #95 (line in Coconut source)
        return _coconut_tail_call_of(_lifted)((_coconut.operator.mul), self, other)  #97 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> NonNegative[T.Any]:  # type: ignore[override]  #100 (line in Coconut source)
        return self * other  # type: ignore[override]  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __minBound__() -> NonNegative[T.Any]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(unsafeFinite)(0)  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    def __maxBound__() -> NonNegative[T.Any]:  #106 (line in Coconut source)
        return infinite  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('finite',))  #106 (line in Coconut source)

def _amount(x: T.Any) -> T.Any:  #109 (line in Coconut source)
    return float("inf") if x.finite is None else x.finite  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_amount)  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _nonnegative(x: T.Any) -> NonNegative[T.Any]:  #112 (line in Coconut source)
    """Where a number is one that has to be nonnegative, as a literal is in Haskell."""  #113 (line in Coconut source)
    if (isinstance)(x, NonNegative):  #114 (line in Coconut source)
        return x  #115 (line in Coconut source)
    if x < 0:  #116 (line in Coconut source)
        raise ValueError("NonNegative values cannot be negative")  #117 (line in Coconut source)
    return _coconut_tail_call_of(NonNegative)(x)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonnegative)  #112 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _lifted(  #121 (line in Coconut source)
    op: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #122 (line in Coconut source)
    x: NonNegative[T.Any],  #123 (line in Coconut source)
    y: T.Any  #124 (line in Coconut source)
    ) -> NonNegative[T.Any]:  #125 (line in Coconut source)
    other = _nonnegative(y)  #126 (line in Coconut source)
    if x.finite is None or other.finite is None:  #129 (line in Coconut source)
        return infinite  #128 (line in Coconut source)
    return _coconut_tail_call_of(NonNegative)(op(x.finite, other.finite))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lifted)  #121 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def finite(x: _coconut_typevar_A_3) -> Maybe[NonNegative[_coconut_typevar_A_3]]:  #134 (line in Coconut source)
    """finite :: (Num a, Ord a) => a -> Maybe (NonNegative a) -- Nothing for a negative number"""  #135 (line in Coconut source)
    if x < 0:  # type: ignore  #136 (line in Coconut source)
        return nothing  # type: ignore  #136 (line in Coconut source)
    return _coconut_tail_call_of(Just)(NonNegative(x))  # type: ignore  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finite)  #134 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def finiteWord(x: int) -> NonNegative[int]:  #139 (line in Coconut source)
    """finiteWord :: Word -> NonNegative Word"""  #140 (line in Coconut source)
    return _coconut_tail_call_of(_nonnegative)(x)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finiteWord)  #139 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def unsafeFinite(x: _coconut_typevar_A_4) -> NonNegative[_coconut_typevar_A_4]:  #144 (line in Coconut source)
    """unsafeFinite :: a -> NonNegative a -- without a check"""  #145 (line in Coconut source)
    return _coconut_tail_call_of(NonNegative)(x)  #146 (line in Coconut source)


#: infinite :: NonNegative a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFinite)  #144 (line in Coconut source)


infinite: NonNegative[T.Any] = NonNegative(None)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def getFinite(x: NonNegative[_coconut_typevar_A_5]) -> Maybe[_coconut_typevar_A_5]:  #153 (line in Coconut source)
    """getFinite :: NonNegative a -> Maybe a"""  #154 (line in Coconut source)
    if x.finite is None:  #155 (line in Coconut source)
        return nothing  #155 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x.finite)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFinite)  #153 (line in Coconut source)


class _Amount(_Semiring):  #158 (line in Coconut source)
    """The labels that are a NonNegative."""  #159 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _infinity: str  #161 (line in Coconut source)

    @_coconut_tco  #163 (line in Coconut source)
    def __show__(self: T.Any) -> str:  #163 (line in Coconut source)
        if self.amount.finite is None:  #164 (line in Coconut source)
            return self._infinity  #164 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.amount.finite)  #164 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #163 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #163 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #169 (line in Coconut source)
if TYPE_CHECKING:  #169 (line in Coconut source)
    class _coconut_data_fields_Distance(_coconut.data_own.lt, _coconut.typing.Tuple['NonNegative[_coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #169 (line in Coconut source)
        __match_args__ = ('amount',)  #169 (line in Coconut source)
        def __new__(cls, amount: 'NonNegative[_coconut_typevar_A_6]'):  #169 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #169 (line in Coconut source)
        @_coconut.property  #169 (line in Coconut source)
        def amount(self) -> 'NonNegative[_coconut_typevar_A_6]':  #169 (line in Coconut source)
            raise _coconut.NotImplementedError()  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    class _coconut_data_fields_Distance(_coconut.NamedTuple("Distance", [("amount", 'NonNegative[_coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #169 (line in Coconut source)
        __slots__ = ()  #169 (line in Coconut source)
@derive_data_methods  #168 (line in Coconut source)
class Distance(_coconut_data_fields_Distance[_coconut_typevar_A_6], _Amount, _coconut.typing.Generic[_coconut_typevar_A_6]):  #169 (line in Coconut source)
    """
    newtype Distance a -- of the shortest path, where zero is infinitely far
    """  #172 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('amount',)  #169 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        amount: NonNegative[_coconut_typevar_A_6]  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #169 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #169 (line in Coconut source)
        __iter_getitem__ = None  #169 (line in Coconut source)
    _infinity = "distance infinite"  #173 (line in Coconut source)

    def __lt__(self, other: tuple) -> bool:  #175 (line in Coconut source)
        return self.amount < other[0]  #175 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> Distance[_coconut_typevar_A_6]:  #177 (line in Coconut source)
        return min(self, other)  #177 (line in Coconut source)


    @staticmethod  #179 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def __mempty__() -> Distance[T.Any]:  #180 (line in Coconut source)
        return _coconut_tail_call_of(Distance)(infinite)  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __times__(self, other: T.Any) -> Distance[_coconut_typevar_A_6]:  #182 (line in Coconut source)
        return _coconut_tail_call_of(Distance)(  #182 (line in Coconut source)
            self.amount + other.amount)  #183 (line in Coconut source)


    @staticmethod  #186 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def __one__() -> Distance[T.Any]:  #187 (line in Coconut source)
        return _coconut_tail_call_of(distance)(0)  #187 (line in Coconut source)


    @_coconut_tco  #189 (line in Coconut source)
    def __star__(self) -> Distance[T.Any]:  #189 (line in Coconut source)
        return _coconut_tail_call_of(distance)(0)  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #189 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def distance(x: _coconut.typing.Union[NonNegative[_coconut_typevar_A_7], _coconut_typevar_A_7]) -> Distance[_coconut_typevar_A_7]:  #192 (line in Coconut source)
    """distance :: NonNegative a -> Distance a"""  #193 (line in Coconut source)
    return _coconut_tail_call_of(Distance)(_nonnegative(x))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance)  #192 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #197 (line in Coconut source)

def getDistance(x: Distance[_coconut_typevar_A_8]) -> NonNegative[_coconut_typevar_A_8]:  #197 (line in Coconut source)
    """getDistance :: Distance a -> NonNegative a"""  #198 (line in Coconut source)
    return x.amount  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDistance)  #197 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #203 (line in Coconut source)
if TYPE_CHECKING:  #203 (line in Coconut source)
    class _coconut_data_fields_Capacity(_coconut.data_own.lt, _coconut.typing.Tuple['NonNegative[_coconut_typevar_A_9]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #203 (line in Coconut source)
        __match_args__ = ('amount',)  #203 (line in Coconut source)
        def __new__(cls, amount: 'NonNegative[_coconut_typevar_A_9]'):  #203 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #203 (line in Coconut source)
        @_coconut.property  #203 (line in Coconut source)
        def amount(self) -> 'NonNegative[_coconut_typevar_A_9]':  #203 (line in Coconut source)
            raise _coconut.NotImplementedError()  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    class _coconut_data_fields_Capacity(_coconut.NamedTuple("Capacity", [("amount", 'NonNegative[_coconut_typevar_A_9]')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #203 (line in Coconut source)
        __slots__ = ()  #203 (line in Coconut source)
@derive_data_methods  #202 (line in Coconut source)
class Capacity(_coconut_data_fields_Capacity[_coconut_typevar_A_9], _Amount, _coconut.typing.Generic[_coconut_typevar_A_9]):  #203 (line in Coconut source)
    """
    newtype Capacity a -- of the widest path, whose capacity is that of its narrowest edge
    """  #206 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('amount',)  #203 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #203 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #203 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        amount: NonNegative[_coconut_typevar_A_9]  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #203 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #203 (line in Coconut source)
        __iter_getitem__ = None  #203 (line in Coconut source)
    _infinity = "capacity infinite"  #207 (line in Coconut source)

    def __lt__(self, other: tuple) -> bool:  #209 (line in Coconut source)
        return self.amount < other[0]  #209 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> Capacity[_coconut_typevar_A_9]:  #211 (line in Coconut source)
        return max(self, other)  #211 (line in Coconut source)


    @staticmethod  #213 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def __mempty__() -> Capacity[T.Any]:  #214 (line in Coconut source)
        return _coconut_tail_call_of(capacity)(0)  #214 (line in Coconut source)


    def __times__(self, other: T.Any) -> Capacity[_coconut_typevar_A_9]:  #216 (line in Coconut source)
        return min(self, other)  #216 (line in Coconut source)


    @staticmethod  #218 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def __one__() -> Capacity[T.Any]:  #219 (line in Coconut source)
        return _coconut_tail_call_of(Capacity)(infinite)  #219 (line in Coconut source)


    @_coconut_tco  #221 (line in Coconut source)
    def __star__(self) -> Capacity[T.Any]:  #221 (line in Coconut source)
        return _coconut_tail_call_of(Capacity)(infinite)  #221 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #221 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def capacity(x: _coconut.typing.Union[NonNegative[_coconut_typevar_A_10], _coconut_typevar_A_10]) -> Capacity[_coconut_typevar_A_10]:  #224 (line in Coconut source)
    """capacity :: NonNegative a -> Capacity a"""  #225 (line in Coconut source)
    return _coconut_tail_call_of(Capacity)(_nonnegative(x))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capacity)  #224 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #229 (line in Coconut source)

def getCapacity(x: Capacity[_coconut_typevar_A_11]) -> NonNegative[_coconut_typevar_A_11]:  #229 (line in Coconut source)
    """getCapacity :: Capacity a -> NonNegative a"""  #230 (line in Coconut source)
    return x.amount  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCapacity)  #229 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #235 (line in Coconut source)
if TYPE_CHECKING:  #235 (line in Coconut source)
    class _coconut_data_fields_Count(_coconut.data_own.lt, _coconut.typing.Tuple['NonNegative[_coconut_typevar_A_12]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #235 (line in Coconut source)
        __match_args__ = ('amount',)  #235 (line in Coconut source)
        def __new__(cls, amount: 'NonNegative[_coconut_typevar_A_12]'):  #235 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #235 (line in Coconut source)
        @_coconut.property  #235 (line in Coconut source)
        def amount(self) -> 'NonNegative[_coconut_typevar_A_12]':  #235 (line in Coconut source)
            raise _coconut.NotImplementedError()  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    class _coconut_data_fields_Count(_coconut.NamedTuple("Count", [("amount", 'NonNegative[_coconut_typevar_A_12]')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #235 (line in Coconut source)
        __slots__ = ()  #235 (line in Coconut source)
@derive_data_methods  #234 (line in Coconut source)
class Count(_coconut_data_fields_Count[_coconut_typevar_A_12], _Amount, _coconut.typing.Generic[_coconut_typevar_A_12]):  #235 (line in Coconut source)
    """
    newtype Count a -- of the paths
    """  #238 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('amount',)  #235 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        amount: NonNegative[_coconut_typevar_A_12]  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #235 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #235 (line in Coconut source)
        __iter_getitem__ = None  #235 (line in Coconut source)
    _infinity = "count infinite"  #239 (line in Coconut source)

    def __lt__(self, other: tuple) -> bool:  #241 (line in Coconut source)
        return self.amount < other[0]  #241 (line in Coconut source)


    @_coconut_tco  #243 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> Count[_coconut_typevar_A_12]:  #243 (line in Coconut source)
        return _coconut_tail_call_of(Count)(self.amount + other.amount)  #243 (line in Coconut source)


    @staticmethod  #245 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def __mempty__() -> Count[T.Any]:  #246 (line in Coconut source)
        return _coconut_tail_call_of(count)(0)  #246 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def __times__(self, other: T.Any) -> Count[_coconut_typevar_A_12]:  #248 (line in Coconut source)
        return _coconut_tail_call_of(Count)(self.amount * other.amount)  #248 (line in Coconut source)


    @staticmethod  #250 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def __one__() -> Count[T.Any]:  #251 (line in Coconut source)
        return _coconut_tail_call_of(count)(1)  #251 (line in Coconut source)


    @_coconut_tco  #253 (line in Coconut source)
    def __star__(self) -> Count[T.Any]:  #253 (line in Coconut source)
        if self.amount.finite != 0:  #254 (line in Coconut source)
            return _coconut_tail_call_of(Count)(infinite)  #254 (line in Coconut source)
        return _coconut_tail_call_of(count)(1)  #254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #253 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def count(x: _coconut.typing.Union[NonNegative[_coconut_typevar_A_13], _coconut_typevar_A_13]) -> Count[_coconut_typevar_A_13]:  #258 (line in Coconut source)
    """count :: NonNegative a -> Count a"""  #259 (line in Coconut source)
    return _coconut_tail_call_of(Count)(_nonnegative(x))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #258 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #263 (line in Coconut source)

def getCount(x: Count[_coconut_typevar_A_14]) -> NonNegative[_coconut_typevar_A_14]:  #263 (line in Coconut source)
    """getCount :: Count a -> NonNegative a"""  #264 (line in Coconut source)
    return x.amount  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCount)  #263 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #269 (line in Coconut source)
if TYPE_CHECKING:  #269 (line in Coconut source)
    class _coconut_data_fields_Minimum(_coconut.data_own.lt, _coconut.typing.Tuple['Maybe[_coconut_typevar_A_15]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_15]):  #269 (line in Coconut source)
        __match_args__ = ('found',)  #269 (line in Coconut source)
        def __new__(cls, found: 'Maybe[_coconut_typevar_A_15]'):  #269 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #269 (line in Coconut source)
        @_coconut.property  #269 (line in Coconut source)
        def found(self) -> 'Maybe[_coconut_typevar_A_15]':  #269 (line in Coconut source)
            raise _coconut.NotImplementedError()  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    class _coconut_data_fields_Minimum(_coconut.NamedTuple("Minimum", [("found", 'Maybe[_coconut_typevar_A_15]')]), _coconut.typing.Generic[_coconut_typevar_A_15]):  #269 (line in Coconut source)
        __slots__ = ()  #269 (line in Coconut source)
@derive_data_methods  #268 (line in Coconut source)
class Minimum(_coconut_data_fields_Minimum[_coconut_typevar_A_15], _Semiring, _coconut.typing.Generic[_coconut_typevar_A_15]):  #269 (line in Coconut source)
    """
    newtype Minimum a -- the least of some values of a Monoid, which <.> puts together; zero is noMinimum
    """  #272 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('found',)  #269 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #269 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #269 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        found: Maybe[_coconut_typevar_A_15]  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #269 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #269 (line in Coconut source)
        __iter_getitem__ = None  #269 (line in Coconut source)

    @_coconut_tco  # type: ignore  #273 (line in Coconut source)
    def __show__(self) -> str:  # type: ignore  #273 (line in Coconut source)
        if self.found == nothing:  # type: ignore  #273 (line in Coconut source)
            return "one"  # type: ignore  #273 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.found.x)  # type: ignore  #273 (line in Coconut source)


    def __lt__(self, other: tuple) -> bool:  #275 (line in Coconut source)
        if (isinstance)(self.found, Just):  #276 (line in Coconut source)
            return not (isinstance)(other[0], Just) or (((asTypeOf)(self.found.x, other[0].x)) < ((asTypeOf)(other[0].x, self.found.x)))  # type: ignore  #277 (line in Coconut source)
        return False  #280 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> Minimum[_coconut_typevar_A_15]:  #282 (line in Coconut source)
        return min(self, other)  #282 (line in Coconut source)


    @staticmethod  #284 (line in Coconut source)
    def __mempty__() -> Minimum[T.Any]:  #285 (line in Coconut source)
        return noMinimum  #285 (line in Coconut source)


    @_coconut_tco  #287 (line in Coconut source)
    def __times__(self, other: T.Any) -> Minimum[_coconut_typevar_A_15]:  #287 (line in Coconut source)
        if (isinstance)(self.found, Just) and other.found != nothing:  #290 (line in Coconut source)
            return _coconut_tail_call_of(minimum_)(  #288 (line in Coconut source)
                mappend(self.found.x, other.found.x))  #289 (line in Coconut source)
        return noMinimum  #290 (line in Coconut source)


    @_coconut_tco  #292 (line in Coconut source)
    def __one__(self) -> Minimum[T.Any]:  #292 (line in Coconut source)
        return _coconut_tail_call_of(minimum_)(  #293 (line in Coconut source)
            (asTypeOf)(mempty, self.found.x) if (isinstance)(self.found, Just) else mempty)  #294 (line in Coconut source)


    @_coconut_tco  #297 (line in Coconut source)
    def __star__(self) -> Minimum[T.Any]:  #297 (line in Coconut source)
        """Since mempty is the least value of a Monoid like list or str, this is one."""  #298 (line in Coconut source)
        return _coconut_tail_call_of(self.__one__)()  #299 (line in Coconut source)


    #: noMinimum :: Minimum a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #299 (line in Coconut source)

noMinimum: Minimum[T.Any] = Minimum(nothing)  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def minimum_(x: _coconut_typevar_A_16) -> Minimum[_coconut_typevar_A_16]:  #306 (line in Coconut source)
    """pure, for a Minimum"""  #307 (line in Coconut source)
    return _coconut_tail_call_of(Minimum)(Just(x))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum_)  #306 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #311 (line in Coconut source)

def getMinimum(x: Minimum[_coconut_typevar_A_17]) -> Maybe[_coconut_typevar_A_17]:  #311 (line in Coconut source)
    """getMinimum :: Minimum a -> Maybe a"""  #312 (line in Coconut source)
    return x.found  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMinimum)  #311 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #316 (line in Coconut source)
if TYPE_CHECKING:  #316 (line in Coconut source)
    class _coconut_data_fields_PowerSet(_coconut.typing.Tuple['T.FrozenSet[_coconut_typevar_A_18]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #316 (line in Coconut source)
        __match_args__ = ('getPowerSet',)  #316 (line in Coconut source)
        def __new__(cls, getPowerSet: 'T.FrozenSet[_coconut_typevar_A_18]'):  #316 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #316 (line in Coconut source)
        @_coconut.property  #316 (line in Coconut source)
        def getPowerSet(self) -> 'T.FrozenSet[_coconut_typevar_A_18]':  #316 (line in Coconut source)
            raise _coconut.NotImplementedError()  #316 (line in Coconut source)
else:  #316 (line in Coconut source)
    class _coconut_data_fields_PowerSet(_coconut.NamedTuple("PowerSet", [("getPowerSet", 'T.FrozenSet[_coconut_typevar_A_18]')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #316 (line in Coconut source)
        __slots__ = ()  #316 (line in Coconut source)
class PowerSet(_coconut_data_fields_PowerSet[_coconut_typevar_A_18], Newtype, _Semiring, _coconut.typing.Generic[_coconut_typevar_A_18]):  #316 (line in Coconut source)
    """
    newtype PowerSet a = PowerSet {getPowerSet :: Set a}
    -- all of some values of a Monoid, which <.> puts together in every way
    """  #320 (line in Coconut source)

    __slots__ = ()  #316 (line in Coconut source)
    _coconut_is_data = True  #316 (line in Coconut source)
    __match_args__ = ('getPowerSet',)  #316 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #316 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #316 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #316 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #316 (line in Coconut source)
    def __eq__(self, other):  #316 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #316 (line in Coconut source)
    def __hash__(self):  #316 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        getPowerSet: T.FrozenSet[_coconut_typevar_A_18]  #316 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #316 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #316 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #316 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #316 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #316 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #316 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPowerSet,) = _coconut.data_field_getters(1)  #316 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #316 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #316 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #316 (line in Coconut source)
        __iter_getitem__ = None  #316 (line in Coconut source)

    def __mappend__(self, other: T.Any) -> PowerSet[_coconut_typevar_A_18]:  #322 (line in Coconut source)
        return PowerSet(  #322 (line in Coconut source)
            self.getPowerSet | other.getPowerSet)  #323 (line in Coconut source)


    @staticmethod  #326 (line in Coconut source)
    def __mempty__() -> PowerSet[T.Any]:  #327 (line in Coconut source)
        return PowerSet(_coconut.frozenset())  #327 (line in Coconut source)


    def __times__(self, other: T.Any) -> PowerSet[_coconut_typevar_A_18]:  #329 (line in Coconut source)
        return PowerSet(  #330 (line in Coconut source)
            _coconut.frozenset([*(mappend(x, y) for x in self.getPowerSet for y in other.getPowerSet)]))  #331 (line in Coconut source)


    def __one__(self) -> PowerSet[T.Any]:  #334 (line in Coconut source)
        return PowerSet(  #334 (line in Coconut source)
            _coconut.frozenset([(asTypeOf)(mempty, next(iter(self.getPowerSet), mempty))]))  #335 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPowerSet',))  #334 (line in Coconut source)

_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #366 (line in Coconut source)
if TYPE_CHECKING:  #339 (line in Coconut source)
    class _coconut_type_first_Label(_coconut.type_first['Label']): pass  # pyright: ignore[reportMissingTypeArgument]  #339 (line in Coconut source)
class _coconut_union_Label(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_19]):  #339 (line in Coconut source)
    """
    data Label a -- a free semiring with a star, which is a regular expression
    """  #342 (line in Coconut source)
    __slots__ = ()  #339 (line in Coconut source)
    if TYPE_CHECKING:  #339 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Label[_coconut.typing.Any]], ...]]'  #339 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Label[_coconut.typing.Any]]]'  #339 (line in Coconut source)
    else:  #339 (line in Coconut source)
        _coconut_union_variants = ('Zero', 'One', 'Symbol', 'Either_', 'Then', 'Star')  #339 (line in Coconut source)

    if TYPE_CHECKING:  #351 (line in Coconut source)
        @_coconut_tco  #351 (line in Coconut source)
        def __showsPrec__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], d: int) -> (_coconut.typing.Callable[[str], str]):  # pyright: ignore[reportGeneralTypeIssues]  #351 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #351 (line in Coconut source)
                if _coconut.isinstance(self, Zero) or _coconut.isinstance(self, One) or _coconut.isinstance(self, Symbol) or _coconut.isinstance(self, Either_) or _coconut.isinstance(self, Then) or _coconut.isinstance(self, Star):  #351 (line in Coconut source)
                    pass  #351 (line in Coconut source)
                else:  #351 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #351 (line in Coconut source)
            if _coconut.isinstance(self, Zero):  #353 (line in Coconut source)
                return showString("0")  #353 (line in Coconut source)
            if _coconut.isinstance(self, One):  #354 (line in Coconut source)
                return showString("1")  #354 (line in Coconut source)
            if _coconut.isinstance(self, Symbol):  #355 (line in Coconut source)
                _coconut_case_x_0 = self.x  #355 (line in Coconut source)
                return showString(show(_coconut_case_x_0))  #355 (line in Coconut source)
            if _coconut.isinstance(self, Either_):  #356 (line in Coconut source)
                _coconut_case_x_1 = self.first  #356 (line in Coconut source)
                _coconut_case_y_0 = self.second  #356 (line in Coconut source)
                return showParen(  #356 (line in Coconut source)
                    d >= 6, lambda s: showsPrec(6, _coconut_case_x_1)(" | " + showsPrec(6, _coconut_case_y_0)(s)))  #357 (line in Coconut source)
            if _coconut.isinstance(self, Then):  #359 (line in Coconut source)
                _coconut_case_x_2 = self.first  #359 (line in Coconut source)
                _coconut_case_y_1 = self.second  #359 (line in Coconut source)
                return showParen(  #359 (line in Coconut source)
                    d >= 7, lambda s: showsPrec(7, _coconut_case_x_2)(" ; " + showsPrec(7, _coconut_case_y_1)(s)))  #360 (line in Coconut source)
            if _coconut.isinstance(self, Star):  #362 (line in Coconut source)
                _coconut_case_x_3 = self.x  #362 (line in Coconut source)
                return showParen(d >= 8, lambda s: showsPrec(8, _coconut_case_x_3)("*" + s))  #362 (line in Coconut source)

            raise _coconut.NotImplementedError  #351 (line in Coconut source)
    else:  #351 (line in Coconut source)
        @_coconut_tco  #351 (line in Coconut source)
        @_coconut_match_params('1 self, d', {"d": 'int', "return": '(_coconut.typing.Callable[[str], str])'}, classdict=_coconut.locals())  #351 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #351 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #351 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #351 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #351 (line in Coconut source)
            if not _coconut_match_check_0:  #353 (line in Coconut source)
                if _coconut_match_args_len == 2:  #353 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #353 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Zero):  #353 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Zero and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Zero, 'Zero', 0)  #353 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #353 (line in Coconut source)
                            if not _coconut_match_kwargs:  #353 (line in Coconut source)
                                _coconut_match_check_0 = True  #353 (line in Coconut source)
                if _coconut_match_check_0:  #353 (line in Coconut source)

                    return _coconut_tail_call_of(showString)("0")  #353 (line in Coconut source)

            if not _coconut_match_check_0:  #354 (line in Coconut source)
                if _coconut_match_args_len == 2:  #354 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #354 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, One):  #354 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is One and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, One, 'One', 0)  #354 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #354 (line in Coconut source)
                            if not _coconut_match_kwargs:  #354 (line in Coconut source)
                                _coconut_match_check_0 = True  #354 (line in Coconut source)
                if _coconut_match_check_0:  #354 (line in Coconut source)

                    return _coconut_tail_call_of(showString)("1")  #354 (line in Coconut source)

            if not _coconut_match_check_0:  #355 (line in Coconut source)
                if _coconut_match_args_len == 2:  #355 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #355 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Symbol):  #355 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Symbol and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Symbol, 'Symbol', 1)  #355 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #355 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #355 (line in Coconut source)
                            if not _coconut_match_kwargs:  #355 (line in Coconut source)
                                _coconut_match_check_0 = True  #355 (line in Coconut source)
                if _coconut_match_check_0:  #355 (line in Coconut source)
                    x = _coconut_match_set_name_x  #355 (line in Coconut source)

                    return _coconut_tail_call_of(showString)(show(x))  #355 (line in Coconut source)

            if not _coconut_match_check_0:  #356 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #356 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #356 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Either_):  #356 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Either_ and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Either_, 'Either_', 2)  #356 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_7  #356 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #356 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #356 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_8[1]  #356 (line in Coconut source)
                            if not _coconut_match_kwargs:  #356 (line in Coconut source)
                                _coconut_match_check_0 = True  #356 (line in Coconut source)
                if _coconut_match_check_0:  #356 (line in Coconut source)
                    x = _coconut_match_set_name_x  #356 (line in Coconut source)
                    y = _coconut_match_set_name_y  #356 (line in Coconut source)
                    d = _coconut_match_set_name_d  #356 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(  #356 (line in Coconut source)
                        d >= 6, lambda s: showsPrec(6, x)(" | " + showsPrec(6, y)(s)))  #357 (line in Coconut source)

            if not _coconut_match_check_0:  #359 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #359 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Then):  #359 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Then and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, Then, 'Then', 2)  #359 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_10  #359 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #359 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #359 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_11[1]  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_0 = True  #359 (line in Coconut source)
                if _coconut_match_check_0:  #359 (line in Coconut source)
                    x = _coconut_match_set_name_x  #359 (line in Coconut source)
                    y = _coconut_match_set_name_y  #359 (line in Coconut source)
                    d = _coconut_match_set_name_d  #359 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(  #359 (line in Coconut source)
                        d >= 7, lambda s: showsPrec(7, x)(" ; " + showsPrec(7, y)(s)))  #360 (line in Coconut source)

            if not _coconut_match_check_0:  #362 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #362 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #362 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Star):  #362 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Star and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Star, 'Star', 1)  #362 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_13  #362 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #362 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #362 (line in Coconut source)
                            if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                _coconut_match_check_0 = True  #362 (line in Coconut source)
                if _coconut_match_check_0:  #362 (line in Coconut source)
                    x = _coconut_match_set_name_x  #362 (line in Coconut source)
                    d = _coconut_match_set_name_d  #362 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(d >= 8, lambda s: showsPrec(8, x)("*" + s))  #362 (line in Coconut source)


            if _coconut_match_check_0 is False:  #351 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)




    @_coconut_tco  #364 (line in Coconut source)
    def __repr__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #364 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #364 (line in Coconut source)


    if TYPE_CHECKING:  #366 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], func: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut_typevar_B_0]) -> Label[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #366 (line in Coconut source)

            if _coconut.isinstance(self, Symbol):  #368 (line in Coconut source)
                _coconut_case_x_4 = self.x  #368 (line in Coconut source)
                return Symbol(func(_coconut_case_x_4))  #368 (line in Coconut source)
            if _coconut.isinstance(self, Either_):  #369 (line in Coconut source)
                _coconut_case_x_5 = self.first  #369 (line in Coconut source)
                _coconut_case_y_2 = self.second  #369 (line in Coconut source)
                return Either_(_coconut_case_x_5.__fmap__(func), _coconut_case_y_2.__fmap__(func))  #369 (line in Coconut source)
            if _coconut.isinstance(self, Then):  #370 (line in Coconut source)
                _coconut_case_x_6 = self.first  #370 (line in Coconut source)
                _coconut_case_y_3 = self.second  #370 (line in Coconut source)
                return Then(_coconut_case_x_6.__fmap__(func), _coconut_case_y_3.__fmap__(func))  #370 (line in Coconut source)
            if _coconut.isinstance(self, Star):  #371 (line in Coconut source)
                _coconut_case_x_7 = self.x  #371 (line in Coconut source)
                return Star(_coconut_case_x_7.__fmap__(func))  #371 (line in Coconut source)
            _coconut_case_x_8 = self  # type: ignore  #372 (line in Coconut source)
            return _coconut_case_x_8  # type: ignore  #372 (line in Coconut source)

    else:  #366 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #366 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #366 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #366 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #366 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #366 (line in Coconut source)
            if not _coconut_match_check_1:  #368 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #368 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #368 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Symbol):  #368 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Symbol and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Symbol, 'Symbol', 1)  #368 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_16  #368 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #368 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_17[0]  #368 (line in Coconut source)
                            if not _coconut_match_kwargs:  #368 (line in Coconut source)
                                _coconut_match_check_1 = True  #368 (line in Coconut source)
                if _coconut_match_check_1:  #368 (line in Coconut source)
                    x = _coconut_match_set_name_x  #368 (line in Coconut source)
                    func = _coconut_match_set_name_func  #368 (line in Coconut source)

                    return Symbol(func(x))  #368 (line in Coconut source)

            if not _coconut_match_check_1:  #369 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #369 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Either_):  #369 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Either_ and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, Either_, 'Either_', 2)  #369 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_19  #369 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #369 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #369 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_20[1]  #369 (line in Coconut source)
                            if not _coconut_match_kwargs:  #369 (line in Coconut source)
                                _coconut_match_check_1 = True  #369 (line in Coconut source)
                if _coconut_match_check_1:  #369 (line in Coconut source)
                    x = _coconut_match_set_name_x  #369 (line in Coconut source)
                    y = _coconut_match_set_name_y  #369 (line in Coconut source)
                    func = _coconut_match_set_name_func  #369 (line in Coconut source)

                    return Either_(x.__fmap__(func), y.__fmap__(func))  #369 (line in Coconut source)

            if not _coconut_match_check_1:  #370 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #370 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #370 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Then):  #370 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Then and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Then, 'Then', 2)  #370 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_22  #370 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #370 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #370 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_23[1]  #370 (line in Coconut source)
                            if not _coconut_match_kwargs:  #370 (line in Coconut source)
                                _coconut_match_check_1 = True  #370 (line in Coconut source)
                if _coconut_match_check_1:  #370 (line in Coconut source)
                    x = _coconut_match_set_name_x  #370 (line in Coconut source)
                    y = _coconut_match_set_name_y  #370 (line in Coconut source)
                    func = _coconut_match_set_name_func  #370 (line in Coconut source)

                    return Then(x.__fmap__(func), y.__fmap__(func))  #370 (line in Coconut source)

            if not _coconut_match_check_1:  #371 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #371 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #371 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #371 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Star):  #371 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Star and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Star, 'Star', 1)  #371 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_25  #371 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #371 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #371 (line in Coconut source)
                            if not _coconut_match_kwargs:  #371 (line in Coconut source)
                                _coconut_match_check_1 = True  #371 (line in Coconut source)
                if _coconut_match_check_1:  #371 (line in Coconut source)
                    x = _coconut_match_set_name_x  #371 (line in Coconut source)
                    func = _coconut_match_set_name_func  #371 (line in Coconut source)

                    return Star(x.__fmap__(func))  #371 (line in Coconut source)

            if not _coconut_match_check_1:  # type: ignore  #372 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #372 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  # type: ignore  #372 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  # type: ignore  #372 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #372 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #372 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #372 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #372 (line in Coconut source)

                    return x  # type: ignore  #372 (line in Coconut source)


            if _coconut_match_check_1 is False:  #366 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)




    if TYPE_CHECKING:  #374 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #374 (line in Coconut source)

            if _coconut.isinstance(self, Zero):  #376 (line in Coconut source)
                _coconut_case_y_4 = other  #376 (line in Coconut source)
                return _coconut_case_y_4  #376 (line in Coconut source)
            if _coconut.isinstance(other, Zero):  #377 (line in Coconut source)
                _coconut_case_x_9 = self  #377 (line in Coconut source)
                return _coconut_case_x_9  #377 (line in Coconut source)
            _coconut_case_item_0 = other  #378 (line in Coconut source)
            if _coconut.isinstance(self, One) and _coconut.bool():  #378 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, One)  #378 (line in Coconut source)
                return One()  #378 (line in Coconut source)
            _coconut_case_item_1 = other  #379 (line in Coconut source)
            if _coconut.isinstance(self, One) and _coconut.bool():  #379 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Star)  #379 (line in Coconut source)
                _coconut_case_x_10 = _coconut_case_item_1.x  #379 (line in Coconut source)
                return Star(_coconut_case_x_10)  #379 (line in Coconut source)
            _coconut_case_item_2 = other  #380 (line in Coconut source)
            if _coconut.isinstance(self, Star) and _coconut.bool():  #380 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, One)  #380 (line in Coconut source)
                _coconut_case_x_11 = self.x  #380 (line in Coconut source)
                return Star(_coconut_case_x_11)  #380 (line in Coconut source)
            _coconut_case_x_12 = _coconut_case_y_5 = _coconut_sentinel  #381 (line in Coconut source)
            return Either_(_coconut_case_x_12, _coconut_case_y_5)  #381 (line in Coconut source)

    else:  #374 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #374 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #374 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #374 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #374 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #374 (line in Coconut source)
            if not _coconut_match_check_2:  #376 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #376 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #376 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #376 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #376 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Zero):  #376 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Zero and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, Zero, 'Zero', 0)  #376 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28  #376 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #376 (line in Coconut source)
                            if not _coconut_match_kwargs:  #376 (line in Coconut source)
                                _coconut_match_check_2 = True  #376 (line in Coconut source)
                if _coconut_match_check_2:  #376 (line in Coconut source)
                    y = _coconut_match_set_name_y  #376 (line in Coconut source)

                    return y  #376 (line in Coconut source)

            if not _coconut_match_check_2:  #377 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #377 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #377 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #377 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Zero):  #377 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Zero and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, Zero, 'Zero', 0)  #377 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #377 (line in Coconut source)
                            if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                _coconut_match_check_2 = True  #377 (line in Coconut source)
                if _coconut_match_check_2:  #377 (line in Coconut source)
                    x = _coconut_match_set_name_x  #377 (line in Coconut source)

                    return x  #377 (line in Coconut source)

            if not _coconut_match_check_2:  #378 (line in Coconut source)
                if not TYPE_CHECKING:  #378 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], One)) if _coconut_match_args_len == 2 else False  #378 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #378 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #378 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #378 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[0]  #378 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_args[1]  #378 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, One))) and (_coconut.isinstance(_coconut_match_temp_33, One)):  #378 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is One and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, One, 'One', 0)  #378 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is One and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, One, 'One', 0)  #378 (line in Coconut source)
                            if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #378 (line in Coconut source)
                                if not _coconut_match_kwargs:  #378 (line in Coconut source)
                                    _coconut_match_check_2 = True  #378 (line in Coconut source)
                    if _coconut_match_check_2:  #378 (line in Coconut source)

                        return One()  #378 (line in Coconut source)

            if not _coconut_match_check_2:  #379 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #379 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #379 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #379 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[0]  #379 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_args[1]  #379 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_36, One))) and (_coconut.isinstance(_coconut_match_temp_37, Star)):  #379 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is One and _coconut.len(_coconut_match_temp_36) == 0 else _coconut_match_data_fields(_coconut_match_temp_36, One, 'One', 0)  #379 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Star and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Star, 'Star', 1)  #379 (line in Coconut source)
                            if (_coconut_match_temp_38 is not None) and (_coconut_match_temp_39 is not None):  #379 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_39[0]  #379 (line in Coconut source)
                                if not _coconut_match_kwargs:  #379 (line in Coconut source)
                                    _coconut_match_check_2 = True  #379 (line in Coconut source)
                    if _coconut_match_check_2:  #379 (line in Coconut source)
                        x = _coconut_match_set_name_x  #379 (line in Coconut source)

                        return Star(x)  #379 (line in Coconut source)

            if not _coconut_match_check_2:  #380 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #380 (line in Coconut source)
                if _coconut_match_args_len == 2:  #380 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #380 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #380 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_40, Star)) and (_coconut.isinstance(_coconut_match_temp_41, One)):  #380 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Star and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Star, 'Star', 1)  #380 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is One and _coconut.len(_coconut_match_temp_41) == 0 else _coconut_match_data_fields(_coconut_match_temp_41, One, 'One', 0)  #380 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #380 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_42[0]  #380 (line in Coconut source)
                            if not _coconut_match_kwargs:  #380 (line in Coconut source)
                                _coconut_match_check_2 = True  #380 (line in Coconut source)
                if _coconut_match_check_2:  #380 (line in Coconut source)
                    x = _coconut_match_set_name_x  #380 (line in Coconut source)

                    return Star(x)  #380 (line in Coconut source)

            if not _coconut_match_check_2:  #381 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #381 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #381 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #381 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #381 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_45  #381 (line in Coconut source)
                    if not _coconut_match_kwargs:  #381 (line in Coconut source)
                        _coconut_match_check_2 = True  #381 (line in Coconut source)
                if _coconut_match_check_2:  #381 (line in Coconut source)
                    x = _coconut_match_set_name_x  #381 (line in Coconut source)
                    y = _coconut_match_set_name_y  #381 (line in Coconut source)

                    return Either_(x, y)  #381 (line in Coconut source)


            if _coconut_match_check_2 is False:  #374 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)




    @staticmethod  #383 (line in Coconut source)
    def __mempty__() -> T.Any:  #384 (line in Coconut source)
        return Zero()  #384 (line in Coconut source)


    @_coconut_tco  #386 (line in Coconut source)
    def __plus__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #386 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #386 (line in Coconut source)


    if TYPE_CHECKING:  #388 (line in Coconut source)
        def __times__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #388 (line in Coconut source)

            if _coconut.isinstance(self, One):  #390 (line in Coconut source)
                _coconut_case_y_6 = other  #390 (line in Coconut source)
                return _coconut_case_y_6  #390 (line in Coconut source)
            if _coconut.isinstance(other, One):  #391 (line in Coconut source)
                _coconut_case_x_13 = self  #391 (line in Coconut source)
                return _coconut_case_x_13  #391 (line in Coconut source)
            if _coconut.isinstance(self, Zero):  #392 (line in Coconut source)
                return Zero()  #392 (line in Coconut source)
            if _coconut.isinstance(other, Zero):  #393 (line in Coconut source)
                return Zero()  #393 (line in Coconut source)
            _coconut_case_x_14 = self  #394 (line in Coconut source)
            _coconut_case_y_7 = other  #394 (line in Coconut source)
            return Then(_coconut_case_x_14, _coconut_case_y_7)  #394 (line in Coconut source)

    else:  #388 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #388 (line in Coconut source)
        def __times__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #388 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #388 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #388 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #388 (line in Coconut source)
            if not _coconut_match_check_3:  #390 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #390 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #390 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, One):  #390 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is One and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, One, 'One', 0)  #390 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_47  #390 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #390 (line in Coconut source)
                            if not _coconut_match_kwargs:  #390 (line in Coconut source)
                                _coconut_match_check_3 = True  #390 (line in Coconut source)
                if _coconut_match_check_3:  #390 (line in Coconut source)
                    y = _coconut_match_set_name_y  #390 (line in Coconut source)

                    return y  #390 (line in Coconut source)

            if not _coconut_match_check_3:  #391 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #391 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1]  #391 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, One):  #391 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is One and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, One, 'One', 0)  #391 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #391 (line in Coconut source)
                            if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                _coconut_match_check_3 = True  #391 (line in Coconut source)
                if _coconut_match_check_3:  #391 (line in Coconut source)
                    x = _coconut_match_set_name_x  #391 (line in Coconut source)

                    return x  #391 (line in Coconut source)

            if not _coconut_match_check_3:  #392 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #392 (line in Coconut source)
                if _coconut_match_args_len == 2:  #392 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #392 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Zero):  #392 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Zero and _coconut.len(_coconut_match_temp_51) == 0 else _coconut_match_data_fields(_coconut_match_temp_51, Zero, 'Zero', 0)  #392 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #392 (line in Coconut source)
                            if not _coconut_match_kwargs:  #392 (line in Coconut source)
                                _coconut_match_check_3 = True  #392 (line in Coconut source)
                if _coconut_match_check_3:  #392 (line in Coconut source)

                    return Zero()  #392 (line in Coconut source)

            if not _coconut_match_check_3:  #393 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
                if _coconut_match_args_len == 2:  #393 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1]  #393 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Zero):  #393 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Zero and _coconut.len(_coconut_match_temp_53) == 0 else _coconut_match_data_fields(_coconut_match_temp_53, Zero, 'Zero', 0)  #393 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #393 (line in Coconut source)
                            if not _coconut_match_kwargs:  #393 (line in Coconut source)
                                _coconut_match_check_3 = True  #393 (line in Coconut source)
                if _coconut_match_check_3:  #393 (line in Coconut source)

                    return Zero()  #393 (line in Coconut source)

            if not _coconut_match_check_3:  #394 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #394 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #394 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #394 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #394 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_56  #394 (line in Coconut source)
                    if not _coconut_match_kwargs:  #394 (line in Coconut source)
                        _coconut_match_check_3 = True  #394 (line in Coconut source)
                if _coconut_match_check_3:  #394 (line in Coconut source)
                    x = _coconut_match_set_name_x  #394 (line in Coconut source)
                    y = _coconut_match_set_name_y  #394 (line in Coconut source)

                    return Then(x, y)  #394 (line in Coconut source)


            if _coconut_match_check_3 is False:  #388 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __times__', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)




    @staticmethod  #396 (line in Coconut source)
    def __zero__() -> T.Any:  #397 (line in Coconut source)
        return Zero()  #397 (line in Coconut source)


    @staticmethod  #399 (line in Coconut source)
    def __one__() -> T.Any:  #400 (line in Coconut source)
        return One()  #400 (line in Coconut source)


    if TYPE_CHECKING:  #402 (line in Coconut source)
        @_coconut_tco  #402 (line in Coconut source)
        def __star__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)

            if _coconut.isinstance(self, Zero):  #404 (line in Coconut source)
                return One()  #404 (line in Coconut source)
            if _coconut.isinstance(self, One):  #405 (line in Coconut source)
                return One()  #405 (line in Coconut source)
            if _coconut.isinstance(self, Star):  #406 (line in Coconut source)
                _coconut_case_x_15 = self.x  #406 (line in Coconut source)
                return star(_coconut_case_x_15)  #406 (line in Coconut source)
            _coconut_case_x_16 = self  #407 (line in Coconut source)
            return Star(_coconut_case_x_16)  #407 (line in Coconut source)


    #: type RegularExpression a = Label a
    else:  #402 (line in Coconut source)
        @_coconut_tco  #402 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Any'}, classdict=_coconut.locals())  #402 (line in Coconut source)
        def __star__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #402 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #402 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #402 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
            if not _coconut_match_check_4:  #404 (line in Coconut source)
                if _coconut_match_args_len == 1:  #404 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #404 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, Zero):  #404 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Zero and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Zero, 'Zero', 0)  #404 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #404 (line in Coconut source)
                            if not _coconut_match_kwargs:  #404 (line in Coconut source)
                                _coconut_match_check_4 = True  #404 (line in Coconut source)
                if _coconut_match_check_4:  #404 (line in Coconut source)

                    return One()  #404 (line in Coconut source)

            if not _coconut_match_check_4:  #405 (line in Coconut source)
                if _coconut_match_args_len == 1:  #405 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #405 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, One):  #405 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is One and _coconut.len(_coconut_match_temp_59) == 0 else _coconut_match_data_fields(_coconut_match_temp_59, One, 'One', 0)  #405 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #405 (line in Coconut source)
                            if not _coconut_match_kwargs:  #405 (line in Coconut source)
                                _coconut_match_check_4 = True  #405 (line in Coconut source)
                if _coconut_match_check_4:  #405 (line in Coconut source)

                    return One()  #405 (line in Coconut source)

            if not _coconut_match_check_4:  #406 (line in Coconut source)
                if _coconut_match_args_len == 1:  #406 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #406 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Star):  #406 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Star and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Star, 'Star', 1)  #406 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #406 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_62[0]  #406 (line in Coconut source)
                            if not _coconut_match_kwargs:  #406 (line in Coconut source)
                                _coconut_match_check_4 = True  #406 (line in Coconut source)
                if _coconut_match_check_4:  #406 (line in Coconut source)
                    x = _coconut_match_set_name_x  #406 (line in Coconut source)

                    return _coconut_tail_call_of(star)(x)  #406 (line in Coconut source)

            if not _coconut_match_check_4:  #407 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #407 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_63  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_4 = True  #407 (line in Coconut source)
                if _coconut_match_check_4:  #407 (line in Coconut source)
                    x = _coconut_match_set_name_x  #407 (line in Coconut source)

                    return Star(x)  #407 (line in Coconut source)




            if _coconut_match_check_4 is False:  #402 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __star__', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #339 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Label = _coconut.class_named(_coconut_py_str('Label'))(_coconut_union_Label)  #339 (line in Coconut source)
class Zero(_coconut_union_Label[_coconut_typevar_A_19], _coconut.collections.namedtuple("Zero", ()), _coconut.union_variant):  #343 (line in Coconut source)
    __slots__ = ()  #343 (line in Coconut source)
    _coconut_is_data = True  #343 (line in Coconut source)
    __match_args__ = ()  #343 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #343 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #343 (line in Coconut source)
    def __eq__(self, other):  #343 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #343 (line in Coconut source)
    def __hash__(self):  #343 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #343 (line in Coconut source)
    if not TYPE_CHECKING:  #343 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #343 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #343 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #343 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #343 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #343 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #343 (line in Coconut source)

class One(_coconut_union_Label[_coconut_typevar_A_19], _coconut.collections.namedtuple("One", ()), _coconut.union_variant):  #344 (line in Coconut source)
    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ()  #344 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)

if TYPE_CHECKING:  #345 (line in Coconut source)
    class _coconut_data_tuple_Symbol(_coconut.typing.Tuple['_coconut_typevar_A_19'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #345 (line in Coconut source)
        pass  #345 (line in Coconut source)
    class _coconut_data_fields_Symbol(_coconut_type_first_Label, _coconut_data_tuple_Symbol[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #345 (line in Coconut source)
        __match_args__ = ('x',)  #345 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_19'):  #345 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #345 (line in Coconut source)
        @_coconut.property  #345 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_19':  #345 (line in Coconut source)
            raise _coconut.NotImplementedError()  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    class _coconut_data_fields_Symbol(_coconut.NamedTuple("Symbol", [("x", '_coconut_typevar_A_19')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #345 (line in Coconut source)
        __slots__ = ()  #345 (line in Coconut source)
class Symbol(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Symbol[_coconut_typevar_A_19], _coconut.union_variant):  #345 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ('x',)  #345 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        x: _coconut_typevar_A_19  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #345 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #345 (line in Coconut source)
if TYPE_CHECKING:  #346 (line in Coconut source)
    class _coconut_data_tuple_Either_(_coconut.typing.Tuple[_coconut.typing.Union['Label[_coconut_typevar_A_19]', '_coconut_never_type_Label'], 'Label[_coconut_typevar_A_19]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #346 (line in Coconut source)
        pass  #346 (line in Coconut source)
    class _coconut_data_fields_Either_(_coconut_type_first_Label, _coconut_data_tuple_Either_[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #346 (line in Coconut source)
        __match_args__ = ('first', 'second')  #346 (line in Coconut source)
        def __new__(cls, first: 'Label[_coconut_typevar_A_19]', second: 'Label[_coconut_typevar_A_19]'):  #346 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #346 (line in Coconut source)
        @_coconut.property  #346 (line in Coconut source)
        def first(self) -> 'Label[_coconut_typevar_A_19]':  #346 (line in Coconut source)
            raise _coconut.NotImplementedError()  #346 (line in Coconut source)
        @_coconut.property  #346 (line in Coconut source)
        def second(self) -> 'Label[_coconut_typevar_A_19]':  #346 (line in Coconut source)
            raise _coconut.NotImplementedError()  #346 (line in Coconut source)
else:  #346 (line in Coconut source)
    class _coconut_data_fields_Either_(_coconut.NamedTuple("Either_", [("first", 'Label[_coconut_typevar_A_19]'), ("second", 'Label[_coconut_typevar_A_19]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #346 (line in Coconut source)
        __slots__ = ()  #346 (line in Coconut source)
class Either_(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Either_[_coconut_typevar_A_19], _coconut.union_variant):  #346 (line in Coconut source)
    __slots__ = ()  #346 (line in Coconut source)
    _coconut_is_data = True  #346 (line in Coconut source)
    __match_args__ = ('first', 'second')  #346 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #346 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #346 (line in Coconut source)
    def __eq__(self, other):  #346 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #346 (line in Coconut source)
    def __hash__(self):  #346 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #346 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        first: Label[_coconut_typevar_A_19]  #346 (line in Coconut source)
        second: Label[_coconut_typevar_A_19]  #346 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #346 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #346 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #346 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #346 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #346 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #346 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #346 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #346 (line in Coconut source)
if TYPE_CHECKING:  #347 (line in Coconut source)
    class _coconut_data_tuple_Then(_coconut.typing.Tuple[_coconut.typing.Union['Label[_coconut_typevar_A_19]', '_coconut_never_type_Label'], 'Label[_coconut_typevar_A_19]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #347 (line in Coconut source)
        pass  #347 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut_type_first_Label, _coconut_data_tuple_Then[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #347 (line in Coconut source)
        __match_args__ = ('first', 'second')  #347 (line in Coconut source)
        def __new__(cls, first: 'Label[_coconut_typevar_A_19]', second: 'Label[_coconut_typevar_A_19]'):  #347 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #347 (line in Coconut source)
        @_coconut.property  #347 (line in Coconut source)
        def first(self) -> 'Label[_coconut_typevar_A_19]':  #347 (line in Coconut source)
            raise _coconut.NotImplementedError()  #347 (line in Coconut source)
        @_coconut.property  #347 (line in Coconut source)
        def second(self) -> 'Label[_coconut_typevar_A_19]':  #347 (line in Coconut source)
            raise _coconut.NotImplementedError()  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    class _coconut_data_fields_Then(_coconut.NamedTuple("Then", [("first", 'Label[_coconut_typevar_A_19]'), ("second", 'Label[_coconut_typevar_A_19]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #347 (line in Coconut source)
        __slots__ = ()  #347 (line in Coconut source)
class Then(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Then[_coconut_typevar_A_19], _coconut.union_variant):  #347 (line in Coconut source)
    __slots__ = ()  #347 (line in Coconut source)
    _coconut_is_data = True  #347 (line in Coconut source)
    __match_args__ = ('first', 'second')  #347 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #347 (line in Coconut source)
    def __eq__(self, other):  #347 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #347 (line in Coconut source)
    def __hash__(self):  #347 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        first: Label[_coconut_typevar_A_19]  #347 (line in Coconut source)
        second: Label[_coconut_typevar_A_19]  #347 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #347 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #347 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #347 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #347 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #347 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #347 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #347 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #347 (line in Coconut source)
if TYPE_CHECKING:  #348 (line in Coconut source)
    class _coconut_data_tuple_Star(_coconut.typing.Tuple[_coconut.typing.Union['Label[_coconut_typevar_A_19]', '_coconut_never_type_Label']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_19]):  #348 (line in Coconut source)
        pass  #348 (line in Coconut source)
    class _coconut_data_fields_Star(_coconut_type_first_Label, _coconut_data_tuple_Star[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_A_19]):  #348 (line in Coconut source)
        __match_args__ = ('x',)  #348 (line in Coconut source)
        def __new__(cls, x: 'Label[_coconut_typevar_A_19]'):  #348 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #348 (line in Coconut source)
        @_coconut.property  #348 (line in Coconut source)
        def x(self) -> 'Label[_coconut_typevar_A_19]':  #348 (line in Coconut source)
            raise _coconut.NotImplementedError()  #348 (line in Coconut source)
else:  #348 (line in Coconut source)
    class _coconut_data_fields_Star(_coconut.NamedTuple("Star", [("x", 'Label[_coconut_typevar_A_19]')]), _coconut.typing.Generic[_coconut_typevar_A_19]):  #348 (line in Coconut source)
        __slots__ = ()  #348 (line in Coconut source)
class Star(_coconut_union_Label[_coconut_typevar_A_19], _coconut_data_fields_Star[_coconut_typevar_A_19], _coconut.union_variant):  #348 (line in Coconut source)
    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('x',)  #348 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        x: Label[_coconut_typevar_A_19]  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #348 (line in Coconut source)

if TYPE_CHECKING:  #339 (line in Coconut source)
    _coconut_never_type_Label: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Symbol[_coconut.typing.Any], _coconut_data_tuple_Either_[_coconut.typing.Any], _coconut_data_tuple_Then[_coconut.typing.Any], _coconut_data_tuple_Star[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #339 (line in Coconut source)
    Label: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Label, Zero[_coconut_typevar_A_19], One[_coconut_typevar_A_19], Symbol[_coconut_typevar_A_19], Either_[_coconut_typevar_A_19], Then[_coconut_typevar_A_19], Star[_coconut_typevar_A_19]]  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    _coconut_union_Label.__union_variants__ = (Zero, One, Symbol, Either_, Then, Star)  #339 (line in Coconut source)
    _coconut_union_Label.__union__ = _coconut_union_Label  #339 (line in Coconut source)
    Label = _coconut_union_Label  #339 (line in Coconut source)

_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #411 (line in Coconut source)
if TYPE_CHECKING:  #411 (line in Coconut source)
    RegularExpression = _coconut.TypeAliasType("RegularExpression", 'Label[_coconut_typevar_A_20]', type_params=(_coconut_typevar_A_20,))  # type: _coconut.typing.TypeAlias  #411 (line in Coconut source)
else:  #411 (line in Coconut source)
    RegularExpression = _coconut_type_alias('RegularExpression', 'Label[_coconut_typevar_A_20]', _coconut.globals(), None, None, (_coconut_typevar_A_20,))  #411 (line in Coconut source)



_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #414 (line in Coconut source)

def symbol(x: _coconut_typevar_A_21) -> Label[_coconut_typevar_A_21]:  #414 (line in Coconut source)
    """symbol :: a -> Label a"""  #415 (line in Coconut source)
    return Symbol(x)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol)  #414 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #419 (line in Coconut source)

def symbols(xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> Label[_coconut_typevar_A_22]:  #419 (line in Coconut source)
    """symbols :: Foldable t => t a -> Label a -- any one of these"""  #420 (line in Coconut source)
    return reduce(lambda below, x: mappend(Symbol(x), below), reversed(list(xs)), Zero())  # type: ignore  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbols)  #419 (line in Coconut source)


def isZero(x: Label[T.Any]) -> bool:  #424 (line in Coconut source)
    """isZero :: Label a -> Bool"""  #425 (line in Coconut source)
    return (_coconut.isinstance)(x, Zero)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZero)  #424 (line in Coconut source)


_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #430 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #430 (line in Coconut source)
if TYPE_CHECKING:  #430 (line in Coconut source)
    class _coconut_data_fields_Optimum(_coconut.typing.Tuple['_coconut_typevar_O_0', '_coconut_typevar_A_23'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_A_23]):  #430 (line in Coconut source)
        __match_args__ = ('getOptimum', 'getArgument')  #430 (line in Coconut source)
        def __new__(cls, getOptimum: '_coconut_typevar_O_0', getArgument: '_coconut_typevar_A_23'):  #430 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #430 (line in Coconut source)
        @_coconut.property  #430 (line in Coconut source)
        def getOptimum(self) -> '_coconut_typevar_O_0':  #430 (line in Coconut source)
            raise _coconut.NotImplementedError()  #430 (line in Coconut source)
        @_coconut.property  #430 (line in Coconut source)
        def getArgument(self) -> '_coconut_typevar_A_23':  #430 (line in Coconut source)
            raise _coconut.NotImplementedError()  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    class _coconut_data_fields_Optimum(_coconut.NamedTuple("Optimum", [("getOptimum", '_coconut_typevar_O_0'), ("getArgument", '_coconut_typevar_A_23')]), _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_A_23]):  #430 (line in Coconut source)
        __slots__ = ()  #430 (line in Coconut source)
@deriving(Ord)  #429 (line in Coconut source)
class Optimum(_coconut_data_fields_Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23], _Semiring, _coconut.typing.Generic[_coconut_typevar_O_0, _coconut_typevar_A_23]):  #430 (line in Coconut source)
    """
    data Optimum o a = Optimum {getOptimum :: o, getArgument :: a}
    -- an argument for which something is optimal, such as the shortest path
    --  with its length; where two are equally good, their arguments are
    --  combined
    """  #436 (line in Coconut source)
    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ('getOptimum', 'getArgument')  #430 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        getOptimum: _coconut_typevar_O_0  #430 (line in Coconut source)
        getArgument: _coconut_typevar_A_23  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #430 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOptimum, getArgument,) = _coconut.data_field_getters(2)  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #430 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #430 (line in Coconut source)
        __iter_getitem__ = None  #430 (line in Coconut source)
    __record_syntax__ = True  #437 (line in Coconut source)

    @_coconut_tco  #439 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #439 (line in Coconut source)
        if self.getOptimum == other.getOptimum:  #440 (line in Coconut source)
            return _coconut_tail_call_of(self._replace)(  #441 (line in Coconut source)
                getArgument=mappend(self.getArgument, other.getArgument))  #442 (line in Coconut source)
        return (  #444 (line in Coconut source)
            self  #445 (line in Coconut source)
            if mappend(self.getOptimum, other.getOptimum) == self.getOptimum  #446 (line in Coconut source)
            else other)  #447 (line in Coconut source)


    @_coconut_tco  #450 (line in Coconut source)
    def __mempty__(self) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #450 (line in Coconut source)
        return _coconut_tail_call_of(Optimum)((asTypeOf)(mempty, self.getOptimum), (asTypeOf)(mempty, self.getArgument))  #451 (line in Coconut source)


    @_coconut_tco  #453 (line in Coconut source)
    def __times__(self, other: T.Any) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #453 (line in Coconut source)
        return _coconut_tail_call_of(Optimum)(  #454 (line in Coconut source)
            times(self.getOptimum, other.getOptimum),  #455 (line in Coconut source)
            times(self.getArgument, other.getArgument))  #456 (line in Coconut source)


    @_coconut_tco  #459 (line in Coconut source)
    def __one__(self) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #459 (line in Coconut source)
        return _coconut_tail_call_of(Optimum)(  #459 (line in Coconut source)
            (asTypeOf)(one, self.getOptimum), (asTypeOf)(one, self.getArgument))  #460 (line in Coconut source)


    @_coconut_tco  #463 (line in Coconut source)
    def __star__(self) -> Optimum[_coconut_typevar_O_0, _coconut_typevar_A_23]:  #463 (line in Coconut source)
        """Going around is no better than not, unless it doesn't make a difference to the optimum."""  #464 (line in Coconut source)
        nowhere = self.__one__()  #465 (line in Coconut source)
        if (  #466 (line in Coconut source)
            self.getOptimum  #467 (line in Coconut source)
            != nowhere.getOptimum  #468 (line in Coconut source)
            == mappend(nowhere.getOptimum, self.getOptimum)):  #469 (line in Coconut source)
            return nowhere  #471 (line in Coconut source)
        return _coconut_tail_call_of(Optimum)(star(self.getOptimum), star(self.getArgument))  #472 (line in Coconut source)


    #: type Path a = [(a, a)]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOptimum', 'getArgument'))  #472 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #476 (line in Coconut source)
if TYPE_CHECKING:  #476 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_A_24])]', type_params=(_coconut_typevar_A_24,))  # type: _coconut.typing.TypeAlias  #476 (line in Coconut source)
else:  #476 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_A_24])]', _coconut.globals(), None, None, (_coconut_typevar_A_24,))  #476 (line in Coconut source)


#: type ShortestPath e a = Optimum (Distance e) (Minimum (Path a))
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #479 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #479 (line in Coconut source)
if TYPE_CHECKING:  #479 (line in Coconut source)
    ShortestPath = _coconut.TypeAliasType("ShortestPath", 'Optimum[Distance[_coconut_typevar_E_0], Minimum[Path[_coconut_typevar_A_25]]]', type_params=(_coconut_typevar_E_0, _coconut_typevar_A_25,))  # type: _coconut.typing.TypeAlias  #479 (line in Coconut source)
else:  #479 (line in Coconut source)
    ShortestPath = _coconut_type_alias('ShortestPath', 'Optimum[Distance[_coconut_typevar_E_0], Minimum[Path[_coconut_typevar_A_25]]]', _coconut.globals(), None, None, (_coconut_typevar_E_0, _coconut_typevar_A_25,))  #479 (line in Coconut source)


#: type AllShortestPaths e a = Optimum (Distance e) (PowerSet (Path a)) -- where a path is a Seq, since a set's elements have to be hashable
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #482 (line in Coconut source)
if TYPE_CHECKING:  #482 (line in Coconut source)
    AllShortestPaths = _coconut.TypeAliasType("AllShortestPaths", 'Optimum[Distance[_coconut_typevar_E_1], PowerSet[Seq[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_A_26])]]]', type_params=(_coconut_typevar_E_1, _coconut_typevar_A_26,))  # type: _coconut.typing.TypeAlias  #482 (line in Coconut source)
else:  #482 (line in Coconut source)
    AllShortestPaths = _coconut_type_alias('AllShortestPaths', 'Optimum[Distance[_coconut_typevar_E_1], PowerSet[Seq[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_A_26])]]]', _coconut.globals(), None, None, (_coconut_typevar_E_1, _coconut_typevar_A_26,))  #482 (line in Coconut source)


#: type CountShortestPaths e = Optimum (Distance e) (Count Integer)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #485 (line in Coconut source)
if TYPE_CHECKING:  #485 (line in Coconut source)
    CountShortestPaths = _coconut.TypeAliasType("CountShortestPaths", 'Optimum[Distance[_coconut_typevar_E_2], Count[int]]', type_params=(_coconut_typevar_E_2,))  # type: _coconut.typing.TypeAlias  #485 (line in Coconut source)
else:  #485 (line in Coconut source)
    CountShortestPaths = _coconut_type_alias('CountShortestPaths', 'Optimum[Distance[_coconut_typevar_E_2], Count[int]]', _coconut.globals(), None, None, (_coconut_typevar_E_2,))  #485 (line in Coconut source)


#: type WidestPath e a = Optimum (Capacity e) (Minimum (Path a))
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #488 (line in Coconut source)
_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #488 (line in Coconut source)
if TYPE_CHECKING:  #488 (line in Coconut source)
    WidestPath = _coconut.TypeAliasType("WidestPath", 'Optimum[Capacity[_coconut_typevar_E_3], Minimum[Path[_coconut_typevar_A_27]]]', type_params=(_coconut_typevar_E_3, _coconut_typevar_A_27,))  # type: _coconut.typing.TypeAlias  #488 (line in Coconut source)
else:  #488 (line in Coconut source)
    WidestPath = _coconut_type_alias('WidestPath', 'Optimum[Capacity[_coconut_typevar_E_3], Minimum[Path[_coconut_typevar_A_27]]]', _coconut.globals(), None, None, (_coconut_typevar_E_3, _coconut_typevar_A_27,))  #488 (line in Coconut source)



__all__ = [  #491 (line in Coconut source)
    "zero",  #492 (line in Coconut source)
    "NonNegative",  #493 (line in Coconut source)
    "finite",  #494 (line in Coconut source)
    "finiteWord",  #495 (line in Coconut source)
    "unsafeFinite",  #496 (line in Coconut source)
    "infinite",  #497 (line in Coconut source)
    "getFinite",  #498 (line in Coconut source)
    "Distance",  #499 (line in Coconut source)
    "distance",  #500 (line in Coconut source)
    "getDistance",  #501 (line in Coconut source)
    "Capacity",  #502 (line in Coconut source)
    "capacity",  #503 (line in Coconut source)
    "getCapacity",  #504 (line in Coconut source)
    "Count",  #505 (line in Coconut source)
    "count",  #506 (line in Coconut source)
    "getCount",  #507 (line in Coconut source)
    "Minimum",  #508 (line in Coconut source)
    "noMinimum",  #509 (line in Coconut source)
    "minimum_",  #510 (line in Coconut source)
    "getMinimum",  #511 (line in Coconut source)
    "PowerSet",  #512 (line in Coconut source)
    "Label",  #513 (line in Coconut source)
    "symbol",  #514 (line in Coconut source)
    "symbols",  #515 (line in Coconut source)
    "isZero",  #516 (line in Coconut source)
    "Optimum",  #517 (line in Coconut source)
    "RegularExpression",  #518 (line in Coconut source)
    "Path",  #519 (line in Coconut source)
    "ShortestPath",  #520 (line in Coconut source)
    "AllShortestPaths",  #521 (line in Coconut source)
    "CountShortestPaths",  #522 (line in Coconut source)
    "WidestPath",  #523 (line in Coconut source)
    "Zero",  #524 (line in Coconut source)
    "One",  #525 (line in Coconut source)
    "Symbol",  #526 (line in Coconut source)
    "Either_",  #527 (line in Coconut source)
    "Then",  #528 (line in Coconut source)
    "Star", "_coconut_op_U3c_U2b_U3e", "_coconut_op_U3c_U2e_U3e",  #529 (line in Coconut source)
    "plus",  #532 (line in Coconut source)
    "times",  #533 (line in Coconut source)
    "one",  #534 (line in Coconut source)
    "star"]  #535 (line in Coconut source)
