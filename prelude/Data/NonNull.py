#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc6ec7b5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/NonNull.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.NonNull: containers that are known to have something in them (the
mono-traversable package), so that head, maximum, and the like always have an
answer.

    match fromNullable("hello"):
        case Just(s):
            head(s), tail(s)       # "h", "ello"
        case Nothing():
            ...

The functions of Data.MonoTraversable and Data.Sequences take them too. Import
this module qualified, since its names are those of other functions. Haskell's
x <| xs is ncons(x, toNullable(xs)) here, since <| is one of Coconut's pipes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.deriving import deriving  #20 (line in Coconut source)
from prelude.base.deriving import Ord  #20 (line in Coconut source)
from prelude.base.deriving import Read  #20 (line in Coconut source)
from prelude.base.foldable import toList  #21 (line in Coconut source)
from prelude.base.foldable import traverse  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Ordering  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #23 (line in Coconut source)
import prelude.Data.MonoTraversable as _O  #24 (line in Coconut source)
import prelude.Data.Sequences as _S  #25 (line in Coconut source)
from prelude.Data.MonoTraversable import _append  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import _like  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import onull  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import opoint  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import otoList  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #27 (line in Coconut source)


class NullError(Exception):  #30 (line in Coconut source)
    """
    data NullError = NullError String
    """  #33 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_NonNull(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('toNullable',)  #37 (line in Coconut source)
        def __new__(cls, toNullable: '_coconut_typevar_A_0'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def toNullable(self) -> '_coconut_typevar_A_0':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_NonNull(_coconut.NamedTuple("NonNull", [("toNullable", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
@deriving(Ord, Read)  #36 (line in Coconut source)
class NonNull(_coconut_data_fields_NonNull[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    """
    newtype NonNull mono = NonNull {toNullable :: mono}
    -- use fromNullable to make one
    """  #41 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('toNullable',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        toNullable: _coconut_typevar_A_0  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toNullable,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    __record_syntax__ = True  #42 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __toList__(self) -> T.Any:  #44 (line in Coconut source)
        return _coconut_tail_call_of(toList)(T.cast(T.Any, self.toNullable))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #46 (line in Coconut source)
        return _coconut_tail_call_of(NonNull)(fmap(func, self.toNullable))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NonNull, traverse(func, self.toNullable))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __mappend__(self, other: NonNull[_coconut_typevar_B_0]) -> NonNull[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(NonNull)(T.cast(T.Any, _append(self.toNullable, other.toNullable)))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __fromElements__(self, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #55 (line in Coconut source)
        """The same kind of container with other elements."""  #56 (line in Coconut source)
        return _coconut_tail_call_of(NonNull)(_like(self.toNullable, xs))  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __extract__(self) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(head)(self)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __extend__(self, func: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #61 (line in Coconut source)
        """Something for each element, from it and what comes after it."""  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.__fromElements__)(  #63 (line in Coconut source)
            (func(NonNull(rest)) for rest in _S.tails(self.toNullable)[:-1]))  #64 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __opoint__(args: _coconut.typing.Sequence[T.Any], x: T.Any) -> T.Any:  #68 (line in Coconut source)
        return _coconut_tail_call_of(NonNull)(opoint(args[0], x))  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toNullable',))  #68 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def fromNullable(xs: _coconut_typevar_M_0) -> Maybe[NonNull[_coconut_typevar_M_0]]:  #71 (line in Coconut source)
    """
    fromNullable :: MonoFoldable mono => mono -> Maybe (NonNull mono)
    """  #74 (line in Coconut source)
    if onull(xs):  #75 (line in Coconut source)
        return nothing  #75 (line in Coconut source)
    return _coconut_tail_call_of(Just)(NonNull(xs))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNullable)  #71 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def impureNonNull(xs: _coconut_typevar_M_1) -> NonNull[_coconut_typevar_M_1]:  #78 (line in Coconut source)
    """
    impureNonNull :: MonoFoldable mono => mono -> NonNull mono
    -- raises a NullError if there's nothing in it
    """  #82 (line in Coconut source)
    if onull(xs):  #83 (line in Coconut source)
        raise NullError("Data.NonNull.impureNonNull: expected non-null")  #84 (line in Coconut source)
    return _coconut_tail_call_of(NonNull)(xs)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impureNonNull)  #78 (line in Coconut source)


nonNull = impureNonNull  #88 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #91 (line in Coconut source)

def toNullable(xs: NonNull[_coconut_typevar_M_2]) -> _coconut_typevar_M_2:  #91 (line in Coconut source)
    """
    toNullable :: NonNull mono -> mono
    """  #94 (line in Coconut source)
    return xs.toNullable  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNullable)  #91 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def fromNonEmpty(tp: TypeForm[_coconut_typevar_M_3], xs: NonEmpty[T.Any]) -> NonNull[_coconut_typevar_M_3]:  #98 (line in Coconut source)
    """
    fromNonEmpty :: IsSequence seq => NonEmpty (Element seq) -> NonNull seq
    -- a sequence of the type tp
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(NonNull)(_S.fromList(tp, otoList(xs)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNonEmpty)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def toNonEmpty(xs: NonNull[T.Any]) -> NonEmpty[T.Any]:  #106 (line in Coconut source)
    """
    toNonEmpty :: MonoFoldable mono => NonNull mono -> NonEmpty (Element mono)
    """  #109 (line in Coconut source)
    _coconut_where_items_0 = otoList(xs)  #111 (line in Coconut source)


    return _coconut_tail_call_of(NonEmpty)(_coconut_where_items_0[0], _coconut_where_items_0[1:])  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNonEmpty)  #106 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def toMinList(xs: NonEmpty[_coconut_typevar_A_1]) -> NonNull[_coconut.typing.Sequence[_coconut_typevar_A_1]]:  #114 (line in Coconut source)
    """
    toMinList :: NonEmpty a -> NonNull [a]
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(NonNull)(otoList(xs))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMinList)  #114 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def ncons(x: T.Any, xs: _coconut_typevar_M_4) -> NonNull[_coconut_typevar_M_4]:  #121 (line in Coconut source)
    """
    ncons :: SemiSequence seq => Element seq -> seq -> NonNull seq
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(NonNull)(_S.cons(x, xs))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ncons)  #121 (line in Coconut source)


_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #128 (line in Coconut source)

def nuncons(xs: NonNull[_coconut_typevar_M_5]) -> (_coconut.typing.Tuple[T.Any, Maybe[NonNull[_coconut_typevar_M_5]]]):  #128 (line in Coconut source)
    """
    nuncons :: IsSequence seq => NonNull seq -> (Element seq, Maybe (NonNull seq))
    """  #131 (line in Coconut source)
    return head(xs), fromNullable(tail(xs))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nuncons)  #128 (line in Coconut source)


_coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #135 (line in Coconut source)

def splitFirst(xs: NonNull[_coconut_typevar_M_6]) -> (_coconut.typing.Tuple[T.Any, _coconut_typevar_M_6]):  #135 (line in Coconut source)
    """
    splitFirst :: IsSequence seq => NonNull seq -> (Element seq, seq)
    """  #138 (line in Coconut source)
    return head(xs), tail(xs)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitFirst)  #135 (line in Coconut source)


_coconut_typevar_M_7 = _coconut.typing.TypeVar("_coconut_typevar_M_7", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def nfilter(pred: _coconut.typing.Callable[[T.Any], bool], xs: NonNull[_coconut_typevar_M_7]) -> _coconut_typevar_M_7:  #142 (line in Coconut source)
    """
    nfilter :: IsSequence seq => (Element seq -> Bool) -> NonNull seq -> seq
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_S.filter)(pred, xs.toNullable)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfilter)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def nfilterM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: NonNull[T.Any]) -> T.Any:  #149 (line in Coconut source)
    """
    nfilterM :: (Monad m, IsSequence seq) => (Element seq -> m Bool) -> NonNull seq -> m seq
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_S.filterM)(pred, xs.toNullable)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfilterM)  #149 (line in Coconut source)


_coconut_typevar_M_8 = _coconut.typing.TypeVar("_coconut_typevar_M_8", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def nReplicate(tp: TypeForm[_coconut_typevar_M_8], n: int, x: T.Any) -> NonNull[_coconut_typevar_M_8]:  #156 (line in Coconut source)
    """
    nReplicate :: IsSequence seq => Index seq -> Element seq -> NonNull seq
    -- at least one x, in a sequence of the type tp
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(NonNull)(_S.replicate(tp, max(1, n), x))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nReplicate)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def head(xs: NonNull[T.Any]) -> T.Any:  #164 (line in Coconut source)
    """
    head :: MonoFoldable mono => NonNull mono -> Element mono
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_O.headEx)(xs.toNullable)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def last(xs: NonNull[T.Any]) -> T.Any:  #171 (line in Coconut source)
    """
    last :: MonoFoldable mono => NonNull mono -> Element mono
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_O.lastEx)(xs.toNullable)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #171 (line in Coconut source)


_coconut_typevar_M_9 = _coconut.typing.TypeVar("_coconut_typevar_M_9", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def tail(xs: NonNull[_coconut_typevar_M_9]) -> _coconut_typevar_M_9:  #178 (line in Coconut source)
    """
    tail :: IsSequence seq => NonNull seq -> seq
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_S.tailEx)(xs.toNullable)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #178 (line in Coconut source)


_coconut_typevar_M_10 = _coconut.typing.TypeVar("_coconut_typevar_M_10", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def init(xs: NonNull[_coconut_typevar_M_10]) -> _coconut_typevar_M_10:  #185 (line in Coconut source)
    """
    init :: IsSequence seq => NonNull seq -> seq
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_S.initEx)(xs.toNullable)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def ofoldMap1(func: _coconut.typing.Callable[[T.Any], T.Any], xs: NonNull[T.Any]) -> T.Any:  #192 (line in Coconut source)
    """
    ofoldMap1 :: (MonoFoldable mono, Semigroup m) => (Element mono -> m) -> NonNull mono -> m
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(_O.ofoldMap1Ex)(func, xs)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldMap1)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def ofold1(xs: NonNull[T.Any]) -> T.Any:  #199 (line in Coconut source)
    """
    ofold1 :: (MonoFoldable mono, Semigroup (Element mono)) => NonNull mono -> Element mono
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(ofoldMap1)(lambda x: x, xs)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofold1)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def ofoldr1(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: NonNull[T.Any]) -> T.Any:  #206 (line in Coconut source)
    """
    ofoldr1 :: MonoFoldable mono => (Element mono -> Element mono -> Element mono) -> NonNull mono -> Element mono
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_O.ofoldr1Ex)(func, xs)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldr1)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def ofoldl1_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: NonNull[T.Any]) -> T.Any:  #213 (line in Coconut source)
    """
    ofoldl1' :: MonoFoldable mono => (Element mono -> Element mono -> Element mono) -> NonNull mono -> Element mono
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_O.ofoldl1Ex_)(func, xs)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofoldl1_)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def maximum(xs: NonNull[T.Any]) -> T.Any:  #220 (line in Coconut source)
    """
    maximum :: (MonoFoldable mono, Ord (Element mono)) => NonNull mono -> Element mono
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_O.maximumEx)(xs)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def minimum(xs: NonNull[T.Any]) -> T.Any:  #227 (line in Coconut source)
    """
    minimum :: (MonoFoldable mono, Ord (Element mono)) => NonNull mono -> Element mono
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(_O.minimumEx)(xs)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def maximumBy(comp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: NonNull[T.Any]) -> T.Any:  #234 (line in Coconut source)
    """
    maximumBy :: MonoFoldable mono => (Element mono -> Element mono -> Ordering) -> NonNull mono -> Element mono
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_O.maximumByEx)(comp, xs)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def minimumBy(comp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: NonNull[T.Any]) -> T.Any:  #241 (line in Coconut source)
    """
    minimumBy :: MonoFoldable mono => (Element mono -> Element mono -> Ordering) -> NonNull mono -> Element mono
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_O.minimumByEx)(comp, xs)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def mapNonNull(func: _coconut.typing.Callable[[T.Any], T.Any], xs: NonNull[T.Any]) -> NonNull[T.Any]:  #248 (line in Coconut source)
    """
    mapNonNull :: (Functor f, MonoFoldable (f b)) => (a -> b) -> NonNull (f a) -> NonNull (f b)
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(xs.__fmap__)(func)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapNonNull)  #248 (line in Coconut source)


__all__ = [  #255 (line in Coconut source)
    "fromNonEmpty",  #256 (line in Coconut source)
    "fromNullable",  #257 (line in Coconut source)
    "head",  #258 (line in Coconut source)
    "impureNonNull",  #259 (line in Coconut source)
    "init",  #260 (line in Coconut source)
    "last",  #261 (line in Coconut source)
    "mapNonNull",  #262 (line in Coconut source)
    "maximum",  #263 (line in Coconut source)
    "maximumBy",  #264 (line in Coconut source)
    "minimum",  #265 (line in Coconut source)
    "minimumBy",  #266 (line in Coconut source)
    "ncons",  #267 (line in Coconut source)
    "nfilter",  #268 (line in Coconut source)
    "nfilterM",  #269 (line in Coconut source)
    "nonNull",  #270 (line in Coconut source)
    "NonNull",  #271 (line in Coconut source)
    "nReplicate",  #272 (line in Coconut source)
    "NullError",  #273 (line in Coconut source)
    "nuncons",  #274 (line in Coconut source)
    "ofold1",  #275 (line in Coconut source)
    "ofoldl1_",  #276 (line in Coconut source)
    "ofoldMap1",  #277 (line in Coconut source)
    "ofoldr1",  #278 (line in Coconut source)
    "splitFirst",  #279 (line in Coconut source)
    "tail",  #280 (line in Coconut source)
    "toMinList",  #281 (line in Coconut source)
    "toNonEmpty",  #282 (line in Coconut source)
    "toNullable"]  #283 (line in Coconut source)
