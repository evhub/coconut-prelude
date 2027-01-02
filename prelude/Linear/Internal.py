#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13c3d353

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Linear/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What prelude.Linear's vectors have in common.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import Monadic  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.foldable import sequenceA  #8 (line in Coconut source)
from prelude.base.elementwise import Elementwise  #9 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #11 (line in Coconut source)


class E(_coconut.NamedTuple("E", [("el", 'T.Any')])):  #14 (line in Coconut source)
    """
    newtype E t = E {el :: forall x. Lens' (t x) x}
    -- one of the places in a vector, as a lens
    """  #18 (line in Coconut source)


    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('el',)  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        el: T.Any  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (el,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('el',))  #14 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
class Vector(Monadic[_coconut_typevar_A_0], Elementwise, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    """
    The base class of the vectors whose elements are the fields of a data type.

    Each is a Functor, an Applicative, a Monad (whose bind is the diagonal: the
    first element of func(the first element), and so on), Foldable,
    Traversable, and Representable (by the names of its fields, or the Es).

    A vector is also a number, as it is in Haskell: anything that can be done to
    numbers is done to each element, and a number by itself is a vector of
    that number. So V2(1, 2) + V2(3, 4) is V2(4, 6), 2 * V2(1, 2) is V2(2, 4), and
    V2(1, 2) * V2(3, 4) is V2(3, 8), which isn't either of the products of
    vectors (see dot and cross).
    """  #34 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)

    # What a type that's laid out in another way defines:

    def _elements(self) -> T.Tuple[T.Any, ...]:  # type: ignore[arg-type]  #39 (line in Coconut source)
        return tuple(tuple.__iter__(self))  # type: ignore[arg-type]  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def _with(self, elements: _coconut.typing.Iterable[T.Any]) -> T.Any:  #41 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*elements)  #41 (line in Coconut source)


    @classmethod  #43 (line in Coconut source)
    def _positions(cls) -> T.Tuple[str, ...]:  # type: ignore[attr-defined]  #44 (line in Coconut source)
        return cls._fields  # type: ignore[attr-defined]  #44 (line in Coconut source)


    @classmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def _of(cls, elements: _coconut.typing.Iterable[T.Any]) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(cls)(*elements)  #47 (line in Coconut source)

    # The rest is in terms of those:


    @_coconut_tco  #51 (line in Coconut source)
    def _zip(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #51 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(map(func, self._elements(), self._same(other)._elements()))  #52 (line in Coconut source)


    def _same(self, other: T.Any) -> T.Any:  #54 (line in Coconut source)
        """A vector like this one, from one that has to be."""  #55 (line in Coconut source)
        if type(other) is not type(self) or len(other._elements()) != len(  #56 (line in Coconut source)
            self._elements()):  #57 (line in Coconut source)
            raise TypeError(f"{other!r} isn't the same kind of vector as {self!r}")  #59 (line in Coconut source)
        return other  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def _coerce(self, x: T.Any) -> T.Any:  #62 (line in Coconut source)
        """A number as a vector like this one."""  #63 (line in Coconut source)
        return _coconut_tail_call_of(self._with)([x,] * len(self._elements()))  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def _arithmetic(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #66 (line in Coconut source)
        """func, on this and another vector or a number."""  #67 (line in Coconut source)
        if type(other) is type(self):  #69 (line in Coconut source)
            return _coconut_tail_call_of(self._zip)(func, other)  #69 (line in Coconut source)
        if (hasattr)(other, "__iter__"):  #70 (line in Coconut source)
            return NotImplemented  #70 (line in Coconut source)
        return _coconut_tail_call_of(self._zip)(func, self._coerce(other))  #71 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def _over(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #74 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #74 (line in Coconut source)
            map(func, self._elements()))  #75 (line in Coconut source)


    @classmethod  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #79 (line in Coconut source)
        return _coconut_tail_call_of(cls._of)([x,] * len(cls._positions()))  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #81 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(func)  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #83 (line in Coconut source)
        return _coconut_tail_call_of(self._zip)((lambda f, x: f(x)), other)  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #85 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #86 (line in Coconut source)
            (self._same(func(x))._elements()[i] for i, x in enumerate(self._elements())))  #87 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(self._elements)()  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #92 (line in Coconut source)
            self._with, sequenceA([func(x) for x in self._elements()]))  #93 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self._zip)(mappend, other)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #98 (line in Coconut source)
        if (_coconut.isinstance)(position, E):  #100 (line in Coconut source)
            return _coconut_tail_call_of(view)(position.el, self)  #99 (line in Coconut source)
        return self._elements()[self._positions().index(position)]  #101 (line in Coconut source)


    @classmethod  #104 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def __tabulate__(cls, func: _coconut.typing.Callable[[str], T.Any]) -> T.Any:  #105 (line in Coconut source)
        return _coconut_tail_call_of(cls._of)(  #105 (line in Coconut source)
            map(func, cls._positions()))  #106 (line in Coconut source)


    def _component(self, name: str) -> T.Any:  #109 (line in Coconut source)
        """The element that _x, _y, _z, or _w is about."""  #110 (line in Coconut source)
        return self._elements()[self._positions().index(name)]  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def _with_component(self, name: str, x: T.Any) -> T.Any:  #113 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #114 (line in Coconut source)
            (x if other == name else y  #115 (line in Coconut source)
            for other, y in zip(self._positions(), self._elements())))  #116 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #114 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #114 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def component(name: str) -> T.Any:  #120 (line in Coconut source)
    """The lens of an element, of any vector that has one by that name."""  #121 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda v: v._component(name), lambda v, x: v._with_component(name, x))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(component)  #120 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def components(like: T.Any, names: str) -> T.Any:  #125 (line in Coconut source)
    """The lens of several elements, as a vector of the type like, such as _xz."""  #126 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _coconut_where_get_0(v: T.Any) -> T.Any:  #127 (line in Coconut source)
        return _coconut_tail_call_of(like._of)((v._component(name) for name in names))  #128 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_get_0, None, lambda: {"T": lambda: T})  #128 (line in Coconut source)


    def _coconut_where_put_0(v: T.Any, xs: T.Any) -> T.Any:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(acc._with_component(name, x)) for [name, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #132 (line in Coconut source)
        else:  #131 (line in Coconut source)
            @_coconut_tco  #131 (line in Coconut source)
            @_coconut_match_params('2 acc, _coconut_match_arg_1')  #131 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
                if TYPE_CHECKING:  #131 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut.unmatched  #131 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut.unmatched  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #131 (line in Coconut source)
                    acc = _coconut.unmatched  #132 (line in Coconut source)
                    name = _coconut.unmatched  #132 (line in Coconut source)
                    x = _coconut.unmatched  #132 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (acc, (name, x))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #131 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #131 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (acc, (name, x))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_0[0]  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #131 (line in Coconut source)
                if _coconut_match_kwargs:  #131 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (acc, (name, x))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #131 (line in Coconut source)
                name = _coconut_match_set_name_name  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #131 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (acc, (name, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)
                return _coconut_tail_call_of(acc._with_component)(name, x)  #132 (line in Coconut source)

        return reduce(  #131 (line in Coconut source)
            (((lambda acc, _coconut_lambda_arg_1: ([(acc._with_component(name, x)) for [name, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #132 (line in Coconut source)
            zip(names, xs._elements()),  #133 (line in Coconut source)
            v)  #134 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_put_0, None, lambda: {"T": lambda: T})  #130 (line in Coconut source)


    return _coconut_tail_call_of(lens)(_coconut_where_get_0, _coconut_where_put_0)  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #125 (line in Coconut source)


__all__ = ["E", "Vector", "component", "components"]  #138 (line in Coconut source)
