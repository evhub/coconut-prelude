#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4d68ddf

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Numeric/Series.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Series (the math-functions package): infinite sequences, their sums, and
continued fractions.

    # exp(x) is the sum of x^n / n!
    exp = x => sumPowerSeries(x, scanSequence((/), 1, enumSequenceFrom(1)))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Numeric.MathFunctions.Constants import m_epsilon  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_Sequence(_coconut.data_ops, _coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __match_args__ = ('start', 'step')  #14 (line in Coconut source)
        def __new__(cls, start: 'T.Any', step: '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]'):  #14 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def start(self) -> 'T.Any':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_Sequence(_coconut.NamedTuple("Sequence", [("start", 'T.Any'), ("step", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class Sequence(_coconut_data_fields_Sequence[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    data Sequence a = forall s. Sequence s (s -> (a, s))
    -- where to start, and what gives an element and where to go on from. It's
    --  an Applicative, whose arithmetic is that of the elements.
    """  #19 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('start', 'step')  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        start: T.Any  #14 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, step,) = _coconut.data_field_getters(2)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Sequence[_coconut_typevar_B_0]:  #21 (line in Coconut source)
        return Sequence((), lambda s: (x, s))  #21 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Sequence[_coconut_typevar_B_1]:  #23 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #24 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #24 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #24 (line in Coconut source)
                x = _coconut.unmatched  #24 (line in Coconut source)
                s = _coconut.unmatched  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #24 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #24 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_0[1]  #24 (line in Coconut source)
            if _coconut_match_kwargs:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)
            x = _coconut_match_set_name_x  #24 (line in Coconut source)
            s = _coconut_match_set_name_s  #24 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #24 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #24 (line in Coconut source)
            return (func(x), s)  #24 (line in Coconut source)

        return Sequence(self.start, _coconut_base_compose(self.step, ((_coconut_lambda_0), 0, False)))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __ap__(self, other: T.Any) -> Sequence[T.Any]:  #26 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)(  #26 (line in Coconut source)
            lambda f, x: f(x), self, other)  #27 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #30 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut.operator.add), self, other)  #30 (line in Coconut source)

    @_coconut_tco  #31 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #31 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut.operator.add), other, self)  #31 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #32 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut_minus), self, other)  #32 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut_minus), other, self)  #33 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #34 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut.operator.mul), self, other)  #34 (line in Coconut source)

    @_coconut_tco  #35 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #35 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut.operator.mul), other, self)  #35 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> Sequence[T.Any]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut.operator.truediv), self, other)  #36 (line in Coconut source)

    @_coconut_tco  #37 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> Sequence[T.Any]:  #37 (line in Coconut source)
        return _coconut_tail_call_of(_zipped)((_coconut.operator.truediv), other, self)  #37 (line in Coconut source)

    @_coconut_tco  # type: ignore  #38 (line in Coconut source)
    def __neg__(self) -> Sequence[T.Any]:  # type: ignore  #38 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)((_coconut_minus))  # type: ignore  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __abs__(self) -> Sequence[T.Any]:  #40 (line in Coconut source)
        def _coconut_lambda_1(x: T.Any) -> T.Any:  #41 (line in Coconut source)
            return abs(x)  #41 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #40 (line in Coconut source)
            lambda: {"T": lambda: T})  #41 (line in Coconut source)



        return _coconut_tail_call_of(self.__fmap__)(_coconut_lambda_1)  #40 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(unfold)(self.step, self.start)  #44 (line in Coconut source)


    def __repr__(self) -> str:  #46 (line in Coconut source)
        return "<Sequence>"  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'step'))  #46 (line in Coconut source)

def _zipped(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> Sequence[T.Any]:  #49 (line in Coconut source)
    """The results of op on each pair of elements, where a number is a sequence of itself."""  #50 (line in Coconut source)
    seq1 = xs if (_coconut.isinstance)(xs, Sequence) else Sequence.__pure__(xs)  #51 (line in Coconut source)
    seq2 = ys if (_coconut.isinstance)(ys, Sequence) else Sequence.__pure__(ys)  #52 (line in Coconut source)

    def step(s: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]):  #54 (line in Coconut source)
        _coconut_where_x_0, _coconut_where_s1_0 = seq1.step(s[0])  #56 (line in Coconut source)
        _coconut_where_y_0, _coconut_where_s2_0 = seq2.step(s[1])  #57 (line in Coconut source)

        return (op(_coconut_where_x_0, _coconut_where_y_0), (_coconut_where_s1_0, _coconut_where_s2_0))  #55 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #54 (line in Coconut source)


    return Sequence((seq1.start, seq2.start), step)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zipped)  #49 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def enumSequenceFrom(n: T.Any) -> Sequence[T.Any]:  #62 (line in Coconut source)
    """
    enumSequenceFrom :: Num a => a -> Sequence a
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(enumSequenceFromStep)(n, 1)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumSequenceFrom)  #62 (line in Coconut source)


def enumSequenceFromStep(n: T.Any, step: T.Any) -> Sequence[T.Any]:  #69 (line in Coconut source)
    """
    enumSequenceFromStep :: Num a => a -> a -> Sequence a
    """  #72 (line in Coconut source)
    return Sequence(n, lambda x: (x, x + step))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumSequenceFromStep)  #69 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #76 (line in Coconut source)

def scanSequence(func: _coconut.typing.Callable[[_coconut_typevar_B_2, _coconut_typevar_A_1], _coconut_typevar_B_2], start: _coconut_typevar_B_2, xs: Sequence[_coconut_typevar_A_1]) -> Sequence[_coconut_typevar_B_2]:  #76 (line in Coconut source)
    """
    scanSequence :: (b -> a -> b) -> b -> Sequence a -> Sequence b
    -- scanl
    """  #80 (line in Coconut source)
    return Sequence((start, xs.start), _coconut_partial(_scan_step, func, xs.step))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanSequence)  #76 (line in Coconut source)


def _scan_step(  #84 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #85 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #86 (line in Coconut source)
    s: (_coconut.typing.Tuple[T.Any, T.Any])) -> (  #87 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]):  #88 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_rest_0 = step(s[1])  #90 (line in Coconut source)


    return (s[0], (func(s[0], _coconut_where_x_1), _coconut_where_rest_0))  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scan_step)  #84 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def sumSeries(xs: Sequence[float]) -> float:  #93 (line in Coconut source)
    """
    sumSeries :: Sequence Double -> Double
    -- up to where the terms don't change the sum any more
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_sum_from)(xs.step, *xs.step(xs.start))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumSeries)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _sum_from(step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[float, T.Any])], total: float, s: T.Any) -> float:  #101 (line in Coconut source)
    while True:  #101 (line in Coconut source)
        d, rest = step(s)  #102 (line in Coconut source)
        if abs(d) < m_epsilon * abs(total) or d == 0:  #103 (line in Coconut source)
            return total  #104 (line in Coconut source)
        try:  #105 (line in Coconut source)
            _coconut_tre_check_0 = _sum_from is _coconut_recursive_func_0  #105 (line in Coconut source)
        except _coconut.NameError:  #105 (line in Coconut source)
            _coconut_tre_check_0 = False  #105 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #105 (line in Coconut source)
            (step, total, s,) = (step, total + d, rest,)  #105 (line in Coconut source)
            continue  #105 (line in Coconut source)
        else:  #105 (line in Coconut source)
            return _coconut_tail_call_of(_sum_from)(step, total + d, rest)  #105 (line in Coconut source)
        return None  #101 (line in Coconut source)


_coconut_recursive_func_0 = _sum_from  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum_from)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def sumPowerSeries(x: float, coefficients: Sequence[float]) -> float:  #108 (line in Coconut source)
    """
    sumPowerSeries :: Double -> Sequence Double -> Double
    -- the sum of x^n times the nth coefficient
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(sumSeries)(scanSequence((_coconut.operator.mul), 1.0, Sequence.__pure__(x)) * coefficients)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumPowerSeries)  #108 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def sequenceToList(xs: Sequence[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #116 (line in Coconut source)
    """
    sequenceToList :: Sequence a -> [a]
    -- as an infinite iterator
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(xs.step, xs.start)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceToList)  #116 (line in Coconut source)


_tiny = 1e-60  #124 (line in Coconut source)


def _nonzero(x: float) -> float:  #127 (line in Coconut source)
    return _tiny if x == 0 else x  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonzero)  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def evalContFractionB(terms: Sequence[(_coconut.typing.Tuple[float, float])]) -> float:  #130 (line in Coconut source)
    """
    evalContFractionB :: Sequence (Double, Double) -> Double
    -- b0 + a1 / (b1 + a2 / (b2 + ...)), given each (a, b), of which the first
    --  a isn't used, by the modified Lentz algorithm
    """  #135 (line in Coconut source)
    (_coconut_where___0, _coconut_where_b_0), _coconut_where_rest_1 = terms.step(terms.start)  #137 (line in Coconut source)
    _coconut_where_f_0 = _nonzero(_coconut_where_b_0)  #138 (line in Coconut source)


    return _coconut_tail_call_of(_fraction_from)(terms.step, _coconut_where_f_0, _coconut_where_f_0, 0.0, _coconut_where_rest_1)  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalContFractionB)  #130 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _fraction_from(  #141 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any], T.Any],  #142 (line in Coconut source)
    f: float,  #143 (line in Coconut source)
    c: float,  #144 (line in Coconut source)
    d: float,  #145 (line in Coconut source)
    s: T.Any  #146 (line in Coconut source)
    ) -> float:  #147 (line in Coconut source)
    while True:  #141 (line in Coconut source)
        (a, b), rest = step(s)  #148 (line in Coconut source)
        new_d = 1 / _nonzero(b + a * d)  #149 (line in Coconut source)
        new_c = _nonzero(b + a / c)  #150 (line in Coconut source)
        delta = new_c * new_d  #151 (line in Coconut source)
        if abs(delta - 1) < m_epsilon:  #152 (line in Coconut source)
            return f * delta  #153 (line in Coconut source)
        try:  #154 (line in Coconut source)
            _coconut_tre_check_0 = _fraction_from is _coconut_recursive_func_1  #154 (line in Coconut source)
        except _coconut.NameError:  #154 (line in Coconut source)
            _coconut_tre_check_0 = False  #154 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #154 (line in Coconut source)
            (step, f, c, d, s,) = (step, f * delta, new_c, new_d, rest,)  #154 (line in Coconut source)
            continue  #154 (line in Coconut source)
        else:  #154 (line in Coconut source)
            return _coconut_tail_call_of(_fraction_from)(step, f * delta, new_c, new_d, rest)  #154 (line in Coconut source)
        return None  #141 (line in Coconut source)


_coconut_recursive_func_1 = _fraction_from  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fraction_from)  #141 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "Sequence",  #158 (line in Coconut source)
    "enumSequenceFrom",  #159 (line in Coconut source)
    "enumSequenceFromStep",  #160 (line in Coconut source)
    "scanSequence",  #161 (line in Coconut source)
    "sumSeries",  #162 (line in Coconut source)
    "sumPowerSeries",  #163 (line in Coconut source)
    "sequenceToList",  #164 (line in Coconut source)
    "evalContFractionB"]  #165 (line in Coconut source)
