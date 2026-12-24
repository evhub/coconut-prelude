#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a5f79f6

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Text/Earley/Generator.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Earley.Generator: all of what a grammar matches, from the shortest on.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.Text.Earley.Grammar import Grammar  #8 (line in Coconut source)
from prelude.Text.Earley.Grammar import Prod  #8 (line in Coconut source)
from prelude.Text.Earley.Grammar import runGrammar  #8 (line in Coconut source)
from prelude.Text.Earley.Internal import State  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import Table  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import _Line  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import madeOf  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import position  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import resultsOf  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import startOf  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import tableOf  #9 (line in Coconut source)
from prelude.Text.Earley.Parser import once  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    data Result s t a = Ended (ST s [(a, [t])]) | Generated (ST s [(a, [t])]) (ST s (Result s t a))
    -- the results for each length, with the tokens they're for
    """  #17 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('Ended', 'Generated')  #13 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #13 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('results',)  #18 (line in Coconut source)
        def __new__(cls, results: '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def results(self) -> '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut.typing.NamedTuple("Ended", [("results", '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Ended(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Ended[_coconut_typevar_A_0], _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('results',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        results: _coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results',))  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Generated(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]', '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __match_args__ = ('results', 'next')  #19 (line in Coconut source)
        def __new__(cls, results: '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]', next: '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def results(self) -> '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def next(self) -> '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Generated(_coconut.typing.NamedTuple("Generated", [("results", '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]'), ("next", '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Generated(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Generated[_coconut_typevar_A_0], _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('results', 'next')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        results: _coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]  #19 (line in Coconut source)
        next: _coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results, next,) = _coconut.data_field_getters(2)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results', 'next'))  #19 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    Result = _coconut.typing.Union[Ended[_coconut_typevar_A_0], Generated[_coconut_typevar_A_0]]  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Ended, Generated)  #13 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #13 (line in Coconut source)
    Result = _coconut_union_Result  #13 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    Generator = _coconut.TypeAliasType("Generator", '_coconut.typing.Callable[[], Result[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Generator = _coconut_type_alias('Generator', '_coconut.typing.Callable[[], Result[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #22 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #25 (line in Coconut source)

@_coconut_tco  #25 (line in Coconut source)
def generator(grammar: _coconut.typing.Union[Grammar[Prod[_coconut_typevar_A_2]], Prod[_coconut_typevar_A_2]], tokens: _coconut.typing.Iterable[T.Any]) -> Generator[_coconut_typevar_A_2]:  #25 (line in Coconut source)
    """
    generator :: (forall r. Grammar r (Prod r e t a)) -> [t] -> Generator t a
    -- what a grammar, or a Prod, matches that's made of these tokens
    """  #29 (line in Coconut source)
    among = tuple(tokens)  #30 (line in Coconut source)

    def look(test: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #32 (line in Coconut source)
        found = [(test(token), token) for token in among]  #33 (line in Coconut source)
        return [(result.x, (token,)) for result, token in found if (isinstance)(result, Just)]  #34 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #32 (line in Coconut source)


    return _coconut_tail_call_of(once)(lambda: (lambda table: _generated(table, look, startOf(table)))(tableOf(runGrammar(grammar))))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generator)  #25 (line in Coconut source)


def _generated(table: Table, look: _coconut.typing.Callable[[T.Any], T.List[T.Any]], states: T.List[State]) -> Result:  #39 (line in Coconut source)
    here = position(table, look, _coconut_complex_partial((_coconut_comma_op), {1: ()}, 2, ()), states)  #40 (line in Coconut source)
    results = once(lambda: [(x, list(tokens)) for x, tokens in resultsOf(_made_with_tokens, here.done)])  #41 (line in Coconut source)
    if not here.later:  #42 (line in Coconut source)
        return Ended(results)  #43 (line in Coconut source)
    return Generated(results, once(lambda: _generated(table, look, here.later)))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generated)  #39 (line in Coconut source)


def _made_with_tokens(line: _Line, xs: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]]):  #47 (line in Coconut source)
    parts = tuple(xs)  #48 (line in Coconut source)
    return (madeOf(line, [x for x, _ in parts]), tuple(flatten((tokens for _, tokens in parts))))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_with_tokens)  #47 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def _lengths(gen: Generator[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, T.List[T.Any]])]])]:  #52 (line in Coconut source)
    """The results of each length, as functions, from length 0 on."""  #53 (line in Coconut source)

    def step(after: _coconut.typing.Union[Generator[_coconut_typevar_A_3], None]) -> T.Any:  #55 (line in Coconut source)
        _coconut_case_match_to_0 = after() if after is not None else None  #56 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #57 (line in Coconut source)
            _coconut_match_set_name_results = _coconut_sentinel  #57 (line in Coconut source)
            _coconut_match_set_name_following = _coconut_sentinel  #57 (line in Coconut source)
            results = _coconut_sentinel  #57 (line in Coconut source)
            following = _coconut_sentinel  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Generated):  #57 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Generated and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Generated, 'Generated', 2)  #57 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #57 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_0[0]  #57 (line in Coconut source)
                _coconut_match_set_name_following = _coconut_match_temp_0[1]  #57 (line in Coconut source)
                _coconut_case_match_check_0 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_0:  #57 (line in Coconut source)
            results = _coconut_match_set_name_results  #57 (line in Coconut source)
            following = _coconut_match_set_name_following  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
            return (results, following)  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_sentinel  #59 (line in Coconut source)
                results = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Ended):  #59 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Ended and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Ended, 'Ended', 1)  #59 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                    _coconut_match_set_name_results = _coconut_match_temp_1[0]  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_case_match_check_0:  #59 (line in Coconut source)
                results = _coconut_match_set_name_results  #59 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
                return (results, None)  #60 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
            return None  #62 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Generator": lambda: Generator, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3, "T": lambda: T})  #55 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(step, gen)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lengths)  #52 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #67 (line in Coconut source)

def language(gen: Generator[_coconut_typevar_A_4]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_4, T.List[T.Any]])]:  #67 (line in Coconut source)
    """
    language :: Generator t a -> [(a, [t])]
    -- everything, with what it matches; it's found as it's asked for, since
    --  there can be no end to it
    """  #72 (line in Coconut source)
    return flatten((results() for results in _lengths(gen)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(language)  #67 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #76 (line in Coconut source)

def upTo(length: int, gen: Generator[_coconut_typevar_A_5]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_5, T.List[T.Any]])]:  #76 (line in Coconut source)
    """
    upTo :: Int -> Generator t a -> [(a, [t])]
    -- everything that matches at most this many tokens
    """  #80 (line in Coconut source)
    return [x for results in _coconut_iter_getitem(_lengths(gen), _coconut.slice(None, max(length + 1, 0))) for x in results()]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upTo)  #76 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #84 (line in Coconut source)

def exactly(length: int, gen: Generator[_coconut_typevar_A_6]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_6, T.List[T.Any]])]:  #84 (line in Coconut source)
    """
    exactly :: Int -> Generator t a -> [(a, [t])]
    """  #87 (line in Coconut source)
    return [x for results in _coconut_iter_getitem(_lengths(gen), _coconut.slice(length, length + 1)) for x in results()] if length >= 0 else []  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exactly)  #84 (line in Coconut source)


__all__ = [  #91 (line in Coconut source)
    "Result",  #92 (line in Coconut source)
    "generator",  #93 (line in Coconut source)
    "language",  #94 (line in Coconut source)
    "upTo",  #95 (line in Coconut source)
    "exactly",  #96 (line in Coconut source)
    "Generator",  #97 (line in Coconut source)
    "Ended",  #98 (line in Coconut source)
    "Generated"]  #99 (line in Coconut source)
