#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae623e68

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/List/PointedList/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.PointedList (the pointedlist package): lists that always have an
element in focus, which can be moved.

    menu = fromJust(fromList(["open", "save", "quit"]))
    fromJust(next(menu)).focus == "save"

What's before the focus is kept from nearest to furthest. In
prelude.Data.List.PointedList.Circular, moving past the end goes on from the
start. Many names are the same as builtins, so import it qualified.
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.foldable import traverse  #16 (line in Coconut source)
from prelude.base.show import show  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_PointedList(_coconut.typing.Tuple['T.Tuple[_coconut_typevar_A_0, ...]', '_coconut_typevar_A_0', 'T.Tuple[_coconut_typevar_A_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('reversedPrefix', 'focus', 'suffix')  #22 (line in Coconut source)
        def __new__(cls,  #22 (line in Coconut source)
            reversedPrefix: 'T.Tuple[_coconut_typevar_A_0, ...]',  #23 (line in Coconut source)
            focus: '_coconut_typevar_A_0',  #24 (line in Coconut source)
            suffix: 'T.Tuple[_coconut_typevar_A_0, ...]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def reversedPrefix(self) -> 'T.Tuple[_coconut_typevar_A_0, ...]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def focus(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def suffix(self) -> 'T.Tuple[_coconut_typevar_A_0, ...]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_PointedList(_coconut.NamedTuple("PointedList", [("reversedPrefix", 'T.Tuple[_coconut_typevar_A_0, ...]'), ("focus", '_coconut_typevar_A_0'), ("suffix", 'T.Tuple[_coconut_typevar_A_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class PointedList(_coconut_data_fields_PointedList[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data PointedList a = PointedList { _reversedPrefix :: [a], _focus :: a, _suffix :: [a] }
    -- instance Functor, Foldable, Traversable, Eq, Show
    """  #30 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('reversedPrefix', 'focus', 'suffix')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        reversedPrefix: T.Tuple[_coconut_typevar_A_0, ...]  #22 (line in Coconut source)
        focus: _coconut_typevar_A_0  #22 (line in Coconut source)
        suffix: T.Tuple[_coconut_typevar_A_0, ...]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reversedPrefix, focus, suffix,) = _coconut.data_field_getters(3)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __repr__(self) -> str:  #32 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #32 (line in Coconut source)


    def __show__(self) -> str:  #34 (line in Coconut source)
        return " ".join([  #34 (line in Coconut source)
            show(list(self.reversedPrefix[::-1])), show(self.focus), show(list(self.suffix))])  #35 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> PointedList[_coconut_typevar_B_0]:  #38 (line in Coconut source)
        return PointedList(  #38 (line in Coconut source)
            tuple(map(func, self.reversedPrefix)),  #39 (line in Coconut source)
            func(self.focus),  #40 (line in Coconut source)
            tuple(map(func, self.suffix)))  #41 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #44 (line in Coconut source)
        return [*self.reversedPrefix[::-1], self.focus, *self.suffix]  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: _pointing(xs, index(self)), traverse(func, self.__toList__()))  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reversedPrefix', 'focus', 'suffix'))  #47 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #52 (line in Coconut source)

def _pointing(xs: _coconut.typing.Sequence[_coconut_typevar_A_1], at: int) -> PointedList[_coconut_typevar_A_1]:  #52 (line in Coconut source)
    """The list with its element at a position in focus, which has to be there."""  #53 (line in Coconut source)
    return PointedList(tuple(xs[:at][::-1]), xs[at], tuple(xs[at + 1:]))  #54 (line in Coconut source)


#: reversedPrefix :: Functor f => ([a] -> f [a]) -> PointedList a -> f (PointedList a)
#: -- a lens, like prefix, focus, and suffix
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pointing)  #52 (line in Coconut source)


reversedPrefix = lens(  #59 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.reversedPrefix) if TYPE_CHECKING else _coconut.operator.attrgetter("reversedPrefix")), lambda xs, new: xs._replace(reversedPrefix=tuple(new)))  #60 (line in Coconut source)

#: prefix :: Functor f => ([a] -> f [a]) -> PointedList a -> f (PointedList a)
prefix = lens(  #64 (line in Coconut source)
    lambda xs: xs.reversedPrefix[::-1],  #65 (line in Coconut source)
    lambda xs, new: xs._replace(reversedPrefix=tuple(new)[::-1]))  #66 (line in Coconut source)

#: focus :: Functor f => (a -> f a) -> PointedList a -> f (PointedList a)
focus = lens(((lambda _coconut_obj: _coconut_obj.focus) if TYPE_CHECKING else _coconut.operator.attrgetter("focus")), lambda xs, new: xs._replace(focus=new))  #70 (line in Coconut source)

#: suffix :: Functor f => ([a] -> f [a]) -> PointedList a -> f (PointedList a)
suffix = lens(((lambda _coconut_obj: _coconut_obj.suffix) if TYPE_CHECKING else _coconut.operator.attrgetter("suffix")), lambda xs, new: xs._replace(suffix=tuple(new)))  #73 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #76 (line in Coconut source)

def singleton(x: _coconut_typevar_A_2) -> PointedList[_coconut_typevar_A_2]:  #76 (line in Coconut source)
    """singleton :: a -> PointedList a"""  #77 (line in Coconut source)
    return PointedList((), x, ())  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #76 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> Maybe[PointedList[_coconut_typevar_A_3]]:  #81 (line in Coconut source)
    """fromList :: [a] -> Maybe (PointedList a) -- with the first in focus"""  #82 (line in Coconut source)
    items = tuple(xs)  #83 (line in Coconut source)
    if items:  #84 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_pointing(items, 0))  #84 (line in Coconut source)
    return nothing  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #81 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def fromListEnd(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> Maybe[PointedList[_coconut_typevar_A_4]]:  #87 (line in Coconut source)
    """fromListEnd :: [a] -> Maybe (PointedList a) -- with the last in focus"""  #88 (line in Coconut source)
    items = tuple(xs)  #89 (line in Coconut source)
    if items:  #90 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_pointing(items, len(items) - 1))  #90 (line in Coconut source)
    return nothing  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListEnd)  #87 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def replace(x: _coconut_typevar_A_5, xs: PointedList[_coconut_typevar_A_5]) -> PointedList[_coconut_typevar_A_5]:  #93 (line in Coconut source)
    """replace :: a -> PointedList a -> PointedList a -- what's in focus"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(xs._replace)(focus=x)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #93 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def next(xs: PointedList[_coconut_typevar_A_6]) -> Maybe[PointedList[_coconut_typevar_A_6]]:  #98 (line in Coconut source)
    """next :: PointedList a -> Maybe (PointedList a)"""  #99 (line in Coconut source)
    return _coconut_tail_call_of(moveN)(1, xs)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #98 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def tryNext(xs: PointedList[_coconut_typevar_A_7]) -> PointedList[_coconut_typevar_A_7]:  #103 (line in Coconut source)
    """tryNext :: PointedList a -> PointedList a -- an error at the end"""  #104 (line in Coconut source)
    if atEnd(xs):  #105 (line in Coconut source)
        return _coconut_tail_call_of(error)("cannot move to next element")  #105 (line in Coconut source)
    return PointedList(  #105 (line in Coconut source)
        (xs.focus, *xs.reversedPrefix), xs.suffix[0], xs.suffix[1:])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryNext)  #103 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def previous(xs: PointedList[_coconut_typevar_A_8]) -> Maybe[PointedList[_coconut_typevar_A_8]]:  #110 (line in Coconut source)
    """previous :: PointedList a -> Maybe (PointedList a)"""  #111 (line in Coconut source)
    return _coconut_tail_call_of(moveN)(-1, xs)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(previous)  #110 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def tryPrevious(xs: PointedList[_coconut_typevar_A_9]) -> PointedList[_coconut_typevar_A_9]:  #115 (line in Coconut source)
    """tryPrevious :: PointedList a -> PointedList a -- an error at the start"""  #116 (line in Coconut source)
    if atStart(xs):  #117 (line in Coconut source)
        return _coconut_tail_call_of(error)("cannot move to previous element")  #117 (line in Coconut source)
    return PointedList(  #117 (line in Coconut source)
        xs.reversedPrefix[1:], xs.reversedPrefix[0], (xs.focus, *xs.suffix))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPrevious)  #115 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #122 (line in Coconut source)

def insertLeft(x: _coconut_typevar_A_10, xs: PointedList[_coconut_typevar_A_10]) -> PointedList[_coconut_typevar_A_10]:  #122 (line in Coconut source)
    """insertLeft :: a -> PointedList a -> PointedList a -- it's in focus, before what was"""  #123 (line in Coconut source)
    return PointedList(xs.reversedPrefix, x, (xs.focus, *xs.suffix))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLeft)  #122 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #127 (line in Coconut source)

def insertRight(x: _coconut_typevar_A_11, xs: PointedList[_coconut_typevar_A_11]) -> PointedList[_coconut_typevar_A_11]:  #127 (line in Coconut source)
    """insertRight :: a -> PointedList a -> PointedList a -- it's in focus, after what was"""  #128 (line in Coconut source)
    return PointedList((xs.focus, *xs.reversedPrefix), x, xs.suffix)  #129 (line in Coconut source)


#: insert :: a -> PointedList a -> PointedList a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertRight)  #127 (line in Coconut source)


insert = insertRight  #133 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def deleteLeft(xs: PointedList[_coconut_typevar_A_12]) -> Maybe[PointedList[_coconut_typevar_A_12]]:  #136 (line in Coconut source)
    """
    deleteLeft :: PointedList a -> Maybe (PointedList a)
    -- without what's in focus; what's to the left is, if there's anything there
    """  #140 (line in Coconut source)
    others = [*xs.reversedPrefix[::-1], *xs.suffix]  #141 (line in Coconut source)
    if others:  #142 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_pointing(others, max(index(xs) - 1, 0)))  #142 (line in Coconut source)
    return nothing  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteLeft)  #136 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def deleteRight(xs: PointedList[_coconut_typevar_A_13]) -> Maybe[PointedList[_coconut_typevar_A_13]]:  #145 (line in Coconut source)
    """
    deleteRight :: PointedList a -> Maybe (PointedList a)
    -- without what's in focus; what's to the right is, if there's anything there
    """  #149 (line in Coconut source)
    others = [*xs.reversedPrefix[::-1], *xs.suffix]  #150 (line in Coconut source)
    if others:  #152 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_pointing(others, min(index(xs), len(others) - 1)))  #152 (line in Coconut source)
    return nothing  #152 (line in Coconut source)


#: delete :: PointedList a -> Maybe (PointedList a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteRight)  #145 (line in Coconut source)


delete = deleteRight  #157 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def deleteOthers(xs: PointedList[_coconut_typevar_A_14]) -> PointedList[_coconut_typevar_A_14]:  #160 (line in Coconut source)
    """deleteOthers :: PointedList a -> PointedList a"""  #161 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(xs.focus)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteOthers)  #160 (line in Coconut source)


def length(xs: PointedList[T.Any]) -> int:  #165 (line in Coconut source)
    """length :: PointedList a -> Int"""  #166 (line in Coconut source)
    return len(xs.reversedPrefix) + 1 + len(xs.suffix)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #165 (line in Coconut source)


def atStart(xs: PointedList[T.Any]) -> bool:  #170 (line in Coconut source)
    """atStart :: PointedList a -> Bool"""  #171 (line in Coconut source)
    return not xs.reversedPrefix  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atStart)  #170 (line in Coconut source)


def atEnd(xs: PointedList[T.Any]) -> bool:  #175 (line in Coconut source)
    """atEnd :: PointedList a -> Bool"""  #176 (line in Coconut source)
    return not xs.suffix  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atEnd)  #175 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def positions(xs: PointedList[_coconut_typevar_A_15]) -> PointedList[PointedList[_coconut_typevar_A_15]]:  #180 (line in Coconut source)
    """
    positions :: PointedList a -> PointedList (PointedList a)
    -- the list with each of its elements in focus, at that element's place
    """  #184 (line in Coconut source)
    items = xs.__toList__()  #185 (line in Coconut source)
    return _coconut_tail_call_of(_pointing)([_pointing(items, i) for i in range(len(items))], index(xs))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(positions)  #180 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def contextMap(func: _coconut.typing.Callable[[PointedList[_coconut_typevar_A_16]], _coconut_typevar_B_1], xs: PointedList[_coconut_typevar_A_16]) -> PointedList[_coconut_typevar_B_1]:  #189 (line in Coconut source)
    """contextMap :: (PointedList a -> b) -> PointedList a -> PointedList b"""  #190 (line in Coconut source)
    return _coconut_tail_call_of(positions(xs).__fmap__)(func)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextMap)  #189 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #194 (line in Coconut source)

def withFocus(xs: PointedList[_coconut_typevar_A_17]) -> PointedList[(_coconut.typing.Tuple[_coconut_typevar_A_17, bool])]:  #194 (line in Coconut source)
    """withFocus :: PointedList a -> PointedList (a, Bool) -- whether each is in focus"""  #195 (line in Coconut source)
    return PointedList(  #196 (line in Coconut source)
        tuple(((x, False) for x in xs.reversedPrefix)),  #197 (line in Coconut source)
        (xs.focus, True),  #198 (line in Coconut source)
        tuple(((x, False) for x in xs.suffix)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFocus)  #194 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def moveTo(n: int, xs: PointedList[_coconut_typevar_A_18]) -> Maybe[PointedList[_coconut_typevar_A_18]]:  #203 (line in Coconut source)
    """moveTo :: Int -> PointedList a -> Maybe (PointedList a) -- to a position, from 0"""  #204 (line in Coconut source)
    if 0 <= n < length(xs):  #205 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_pointing(xs.__toList__(), n))  #205 (line in Coconut source)
    return nothing  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveTo)  #203 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def moveN(n: int, xs: PointedList[_coconut_typevar_A_19]) -> Maybe[PointedList[_coconut_typevar_A_19]]:  #208 (line in Coconut source)
    """moveN :: Int -> PointedList a -> Maybe (PointedList a) -- by n to the right"""  #209 (line in Coconut source)
    return _coconut_tail_call_of(moveTo)(index(xs) + n, xs)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveN)  #208 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def find(x: _coconut_typevar_A_20, xs: PointedList[_coconut_typevar_A_20]) -> Maybe[PointedList[_coconut_typevar_A_20]]:  #213 (line in Coconut source)
    """
    find :: Eq a => a -> PointedList a -> Maybe (PointedList a)
    -- with the one that's equal to x and nearest to the focus in focus, or
    --  the one on the left if two are as near
    """  #218 (line in Coconut source)
    at = index(xs)  #219 (line in Coconut source)
    found = [i for i, y in enumerate(xs.__toList__()) if y == x]  #220 (line in Coconut source)
    if found:  #221 (line in Coconut source)
        return _coconut_tail_call_of(moveTo)(min(found, key=lambda i: abs(i - at)), xs)  #221 (line in Coconut source)
    return nothing  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #213 (line in Coconut source)


def index(xs: PointedList[T.Any]) -> int:  #224 (line in Coconut source)
    """index :: PointedList a -> Int -- where the focus is, from 0"""  #225 (line in Coconut source)
    return len(xs.reversedPrefix)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #224 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "PointedList",  #230 (line in Coconut source)
    "reversedPrefix",  #231 (line in Coconut source)
    "prefix",  #232 (line in Coconut source)
    "focus",  #233 (line in Coconut source)
    "suffix",  #234 (line in Coconut source)
    "singleton",  #235 (line in Coconut source)
    "fromList",  #236 (line in Coconut source)
    "fromListEnd",  #237 (line in Coconut source)
    "replace",  #238 (line in Coconut source)
    "next",  #239 (line in Coconut source)
    "tryNext",  #240 (line in Coconut source)
    "previous",  #241 (line in Coconut source)
    "tryPrevious",  #242 (line in Coconut source)
    "insert",  #243 (line in Coconut source)
    "insertLeft",  #244 (line in Coconut source)
    "insertRight",  #245 (line in Coconut source)
    "delete",  #246 (line in Coconut source)
    "deleteLeft",  #247 (line in Coconut source)
    "deleteRight",  #248 (line in Coconut source)
    "deleteOthers",  #249 (line in Coconut source)
    "length",  #250 (line in Coconut source)
    "atStart",  #251 (line in Coconut source)
    "atEnd",  #252 (line in Coconut source)
    "positions",  #253 (line in Coconut source)
    "contextMap",  #254 (line in Coconut source)
    "withFocus",  #255 (line in Coconut source)
    "moveTo",  #256 (line in Coconut source)
    "moveN",  #257 (line in Coconut source)
    "find",  #258 (line in Coconut source)
    "index"]  #259 (line in Coconut source)
