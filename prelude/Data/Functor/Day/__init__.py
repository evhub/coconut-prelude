#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd17dbe6c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Functor/Day/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Day (the kan-extensions package): Day convolution, two Functors
side by side with a function to combine what's in them later.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.Control.Comonad import duplicate  #9 (line in Coconut source)
from prelude.Control.Comonad import extract  #9 (line in Coconut source)
from prelude.Control.Comonad import liftW2  #9 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #10 (line in Coconut source)
from prelude.Data.Functor.Rep import askRep  #11 (line in Coconut source)
from prelude.Data.Functor.Rep import index  #11 (line in Coconut source)


class Day(_coconut.NamedTuple("Day", [("left", 'T.Any'), ("right", 'T.Any'), ("func", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')])):  #14 (line in Coconut source)
    """
    data Day f g a = forall b c. Day (f b) (g c) (b -> c -> a)
    -- an Applicative, a Comonad, or Representable if both functors are
    """  #18 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('left', 'right', 'func')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        left: T.Any  #14 (line in Coconut source)
        right: T.Any  #14 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right, func,) = _coconut.data_field_getters(3)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Day:  #20 (line in Coconut source)
        return Day(  #20 (line in Coconut source)
            self.left, self.right, lambda x, y: func(self.func(x, y)))  #21 (line in Coconut source)


    @staticmethod  #24 (line in Coconut source)
    def __pure__(x: T.Any) -> Day:  #25 (line in Coconut source)
        return Day(pure(()), pure(()), lambda y, z: x)  #25 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __ap__(self, other: Day) -> Day:  #27 (line in Coconut source)
        return _coconut_tail_call_of(self._paired)(other, liftA2)  #27 (line in Coconut source)


    @_coconut_tco  #29 (line in Coconut source)
    def __capply__(self, other: Day) -> Day:  #29 (line in Coconut source)
        return _coconut_tail_call_of(self._paired)(other, liftW2)  #29 (line in Coconut source)


    def _paired(self, other: Day, pair_up: T.Any) -> Day:  #31 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(self.func(a, b)(other.func(c, d))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [b, d] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #35 (line in Coconut source)
        else:  #32 (line in Coconut source)
            @_coconut_tco  #32 (line in Coconut source)
            @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #32 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
                if TYPE_CHECKING:  #32 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut.unmatched  #32 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut.unmatched  #32 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut.unmatched  #32 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut.unmatched  #32 (line in Coconut source)
                    a = _coconut.unmatched  #35 (line in Coconut source)
                    c = _coconut.unmatched  #35 (line in Coconut source)
                    b = _coconut.unmatched  #35 (line in Coconut source)
                    d = _coconut.unmatched  #35 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #32 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
                if not (_coconut_match_args_len == 2):  #32 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c), (b, d))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #32 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #32 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #32 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c), (b, d))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #32 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c), (b, d))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_0[0]  #32 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0[1]  #32 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1[0]  #32 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_1[1]  #32 (line in Coconut source)
                if _coconut_match_kwargs:  #32 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c), (b, d))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
                a = _coconut_match_set_name_a  #32 (line in Coconut source)
                c = _coconut_match_set_name_c  #32 (line in Coconut source)
                b = _coconut_match_set_name_b  #32 (line in Coconut source)
                d = _coconut_match_set_name_d  #32 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #32 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, c), (b, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #32 (line in Coconut source)
                return _coconut_tail_call_of(self.func(a, b))(other.func(c, d))  #35 (line in Coconut source)

        return Day(  #32 (line in Coconut source)
            pair_up((_coconut_comma_op), self.left, other.left),  #33 (line in Coconut source)
            pair_up((_coconut_comma_op), self.right, other.right),  #34 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([(self.func(a, b)(other.func(c, d))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [b, d] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #35 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __extract__(self) -> T.Any:  #38 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(extract(self.left), extract(self.right))  #38 (line in Coconut source)


    def __duplicate__(self) -> Day:  #40 (line in Coconut source)
        return Day(duplicate(self.left), duplicate(self.right), lambda x, y: Day(x, y, self.func))  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __extend__(self, func: _coconut.typing.Callable[[Day], T.Any]) -> Day:  #43 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(func, self.__duplicate__())  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __lower__(self) -> T.Any:  #45 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(self.func, extract(self.left)), self.right)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __indexRep__(self, position: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(index(self.left, position[0]), index(self.right, position[1]))  #48 (line in Coconut source)


    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Day:  #50 (line in Coconut source)
        return Day(askRep(self.left), askRep(self.right), lambda x, y: func((x, y)))  #51 (line in Coconut source)


    def __repr__(self) -> str:  #53 (line in Coconut source)
        return f"Day({self.left!r}, {self.right!r}, ...)"  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right', 'func'))  #53 (line in Coconut source)

def day(fs: T.Any, xs: T.Any) -> Day:  #56 (line in Coconut source)
    """
    day :: f (a -> b) -> g a -> Day f g b
    """  #59 (line in Coconut source)
    return Day(fs, xs, (_coconut_back_pipe))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(day)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def dap(d: Day) -> T.Any:  #63 (line in Coconut source)
    """
    dap :: Applicative f => Day f f a -> f a
    -- combines them, if they're the same Applicative
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(d.func, d.left, d.right)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dap)  #63 (line in Coconut source)


def assoc(d: Day) -> Day:  #71 (line in Coconut source)
    """
    assoc :: Day f (Day g h) a -> Day (Day f g) h a
    """  #74 (line in Coconut source)
    _coconut_where_inner_0 = d.right  #80 (line in Coconut source)


    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, z: ([(d.func(x, _coconut_where_inner_0.func(y, z))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #78 (line in Coconut source)
    else:  #75 (line in Coconut source)
        @_coconut_tco  #75 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, z')  #75 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #75 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #75 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #75 (line in Coconut source)
                x = _coconut.unmatched  #78 (line in Coconut source)
                y = _coconut.unmatched  #78 (line in Coconut source)
                z = _coconut.unmatched  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("z" in _coconut_match_kwargs))):  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), z)', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #75 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("z")  #75 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), z)', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #75 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_2[1]  #75 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_3  #75 (line in Coconut source)
            if _coconut_match_kwargs:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y), z)', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            x = _coconut_match_set_name_x  #75 (line in Coconut source)
            y = _coconut_match_set_name_y  #75 (line in Coconut source)
            z = _coconut_match_set_name_z  #75 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y), z)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
            return _coconut_tail_call_of(d.func)(x, _coconut_where_inner_0.func(y, z))  #78 (line in Coconut source)

    return Day(  #75 (line in Coconut source)
        Day(d.left, _coconut_where_inner_0.left, (_coconut_comma_op)),  #76 (line in Coconut source)
        _coconut_where_inner_0.right,  #77 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, z: ([(d.func(x, _coconut_where_inner_0.func(y, z))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(assoc)  #71 (line in Coconut source)


def disassoc(d: Day) -> Day:  #83 (line in Coconut source)
    """
    disassoc :: Day (Day f g) h a -> Day f (Day g h) a
    """  #86 (line in Coconut source)
    _coconut_where_inner_1 = d.left  #92 (line in Coconut source)


    if TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_lambda_2 = (lambda x, _coconut_lambda_arg_1: ([(d.func(_coconut_where_inner_1.func(x, y), z)) for [y, z] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #90 (line in Coconut source)
    else:  #87 (line in Coconut source)
        @_coconut_tco  #87 (line in Coconut source)
        @_coconut_match_params('2 x, _coconut_match_arg_1')  #87 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #87 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #87 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #87 (line in Coconut source)
                x = _coconut.unmatched  #90 (line in Coconut source)
                y = _coconut.unmatched  #90 (line in Coconut source)
                z = _coconut.unmatched  #90 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs)):  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (x, (y, z))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_args[0]  #87 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[1]  #87 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (x, (y, z))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_4[0]  #87 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_4[1]  #87 (line in Coconut source)
            if _coconut_match_kwargs:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (x, (y, z))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
            x = _coconut_match_set_name_x  #87 (line in Coconut source)
            y = _coconut_match_set_name_y  #87 (line in Coconut source)
            z = _coconut_match_set_name_z  #87 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #87 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (x, (y, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
            return _coconut_tail_call_of(d.func)(_coconut_where_inner_1.func(x, y), z)  #90 (line in Coconut source)

    return Day(  #87 (line in Coconut source)
        _coconut_where_inner_1.left,  #88 (line in Coconut source)
        Day(_coconut_where_inner_1.right, d.right, (_coconut_comma_op)),  #89 (line in Coconut source)
        (((lambda x, _coconut_lambda_arg_1: ([(d.func(_coconut_where_inner_1.func(x, y), z)) for [y, z] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(disassoc)  #83 (line in Coconut source)


def swapped(d: Day) -> Day:  #95 (line in Coconut source)
    """
    swapped :: Day f g a -> Day g f a
    """  #98 (line in Coconut source)
    return Day(d.right, d.left, flip(d.func))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapped)  #95 (line in Coconut source)


def intro1(xs: T.Any) -> Day:  #102 (line in Coconut source)
    """
    intro1 :: f a -> Day Identity f a
    """  #105 (line in Coconut source)
    return Day(Identity(()), xs, lambda _, x: x)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intro1)  #102 (line in Coconut source)


def intro2(xs: T.Any) -> Day:  #109 (line in Coconut source)
    """
    intro2 :: f a -> Day f Identity a
    """  #112 (line in Coconut source)
    return Day(xs, Identity(()), lambda x, _: x)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intro2)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def elim1(d: Day) -> T.Any:  #116 (line in Coconut source)
    """
    elim1 :: Functor f => Day Identity f a -> f a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda y: d.func(d.left.runIdentity, y), d.right)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elim1)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def elim2(d: Day) -> T.Any:  #123 (line in Coconut source)
    """
    elim2 :: Functor f => Day f Identity a -> f a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda x: d.func(x, d.right.runIdentity), d.left)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elim2)  #123 (line in Coconut source)


def trans1(nat: _coconut.typing.Callable[[T.Any], T.Any], d: Day) -> Day:  #130 (line in Coconut source)
    """
    trans1 :: (forall x. f x -> g x) -> Day f h a -> Day g h a
    """  #133 (line in Coconut source)
    return Day(nat(d.left), d.right, d.func)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trans1)  #130 (line in Coconut source)


def trans2(nat: _coconut.typing.Callable[[T.Any], T.Any], d: Day) -> Day:  #137 (line in Coconut source)
    """
    trans2 :: (forall x. g x -> h x) -> Day f g a -> Day f h a
    """  #140 (line in Coconut source)
    return Day(d.left, nat(d.right), d.func)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trans2)  #137 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "Day",  #145 (line in Coconut source)
    "day",  #146 (line in Coconut source)
    "dap",  #147 (line in Coconut source)
    "assoc",  #148 (line in Coconut source)
    "disassoc",  #149 (line in Coconut source)
    "swapped",  #150 (line in Coconut source)
    "intro1",  #151 (line in Coconut source)
    "intro2",  #152 (line in Coconut source)
    "elim1",  #153 (line in Coconut source)
    "elim2",  #154 (line in Coconut source)
    "trans1",  #155 (line in Coconut source)
    "trans2"]  #156 (line in Coconut source)
