#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9dac1288

# Compiled with Coconut version 3.4.0-post_dev144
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
from prelude.Text.Earley.Parser import once  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_type_first_Result(_coconut.type_first['Result']): pass  # pyright: ignore[reportMissingTypeArgument]  #22 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data Result s t a = Ended (ST s [(a, [t])]) | Generated (ST s [(a, [t])]) (ST s (Result s t a))
    -- the results for each length, with the tokens they're for
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('Ended', 'Generated')  #22 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #22 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_tuple_Ended(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        pass  #27 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut_type_first_Result, _coconut_data_tuple_Ended[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('results',)  #27 (line in Coconut source)
        def __new__(cls, results: '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def results(self) -> '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut.NamedTuple("Ended", [("results", '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class Ended(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Ended[_coconut_typevar_A_0], _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('results',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        results: _coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results',))  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_tuple_Generated(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]', '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        pass  #28 (line in Coconut source)
    class _coconut_data_fields_Generated(_coconut_type_first_Result, _coconut_data_tuple_Generated[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('results', 'next')  #28 (line in Coconut source)
        def __new__(cls, results: '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]', next: '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def results(self) -> '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def next(self) -> '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Generated(_coconut.NamedTuple("Generated", [("results", '_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]'), ("next", '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Generated(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Generated[_coconut_typevar_A_0], _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('results', 'next')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        results: _coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[T.Any]])]]  #28 (line in Coconut source)
        next: _coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results, next,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results', 'next'))  #28 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    _coconut_never_type_Result: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Ended[_coconut.typing.Any], _coconut_data_tuple_Generated[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #22 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Result, Ended[_coconut_typevar_A_0], Generated[_coconut_typevar_A_0]]  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Ended, Generated)  #22 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #22 (line in Coconut source)
    Result = _coconut_union_Result  #22 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    Generator = _coconut.TypeAliasType("Generator", '_coconut.typing.Callable[[], Result[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Generator = _coconut_type_alias('Generator', '_coconut.typing.Callable[[], Result[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #31 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def generator(grammar: _coconut.typing.Union[Grammar[Prod[_coconut_typevar_A_2]], Prod[_coconut_typevar_A_2]], tokens: _coconut.typing.Iterable[T.Any]) -> Generator[_coconut_typevar_A_2]:  #34 (line in Coconut source)
    """
    generator :: (forall r. Grammar r (Prod r e t a)) -> [t] -> Generator t a
    -- what a grammar, or a Prod, matches that's made of these tokens
    """  #38 (line in Coconut source)
    among = tuple(tokens)  #39 (line in Coconut source)

    def look(test: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #41 (line in Coconut source)
        found = [(test(token), token) for token in among]  #42 (line in Coconut source)
        return [  #43 (line in Coconut source)
            (result.x, (token,)) for result, token in found if (isinstance)(result, Just)]  #44 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #41 (line in Coconut source)


    return _coconut_tail_call_of(once)(  #47 (line in Coconut source)
        lambda: (lambda table: _generated(  #48 (line in Coconut source)
            table, look, startOf(table)))(  #49 (line in Coconut source)
        tableOf(runGrammar(grammar))))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generator)  #34 (line in Coconut source)


def _generated(  #54 (line in Coconut source)
    table: Table,  #55 (line in Coconut source)
    look: _coconut.typing.Callable[[T.Any], T.List[T.Any]],  #56 (line in Coconut source)
    states: T.List[State]  #57 (line in Coconut source)
    ) -> Result:  #58 (line in Coconut source)
    here = position(table, look, _coconut_complex_partial((_coconut_comma_op), {1: ()}, 2, ()), states)  #59 (line in Coconut source)
    results = once(  #60 (line in Coconut source)
        lambda: [  #61 (line in Coconut source)
            (x, list(tokens)) for x, tokens in resultsOf(_made_with_tokens, here.done)])  #62 (line in Coconut source)
    if not here.later:  #65 (line in Coconut source)
        return Ended(results)  #66 (line in Coconut source)
    return Generated(results, once(lambda: _generated(table, look, here.later)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generated)  #54 (line in Coconut source)


def _made_with_tokens(line: _Line, xs: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]]):  #70 (line in Coconut source)
    parts = tuple(xs)  #71 (line in Coconut source)
    return (  #72 (line in Coconut source)
        madeOf(line, [x for x, _ in parts]),  #73 (line in Coconut source)
        tuple(flatten((tokens for _, tokens in parts))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_with_tokens)  #70 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def _lengths(gen: Generator[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[(_coconut.typing.Callable[[], T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, T.List[T.Any]])]])]:  #78 (line in Coconut source)
    """The results of each length, as functions, from length 0 on."""  #79 (line in Coconut source)

    def step(after: _coconut.typing.Union[Generator[_coconut_typevar_A_3], None]) -> T.Any:  #81 (line in Coconut source)
        _coconut_case_match_to_0 = after() if after is not None else None  #82 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #83 (line in Coconut source)
            _coconut_match_set_name_results = _coconut.unmatched  #83 (line in Coconut source)
            _coconut_match_set_name_following = _coconut.unmatched  #83 (line in Coconut source)
            results = _coconut.unmatched  #83 (line in Coconut source)
            following = _coconut.unmatched  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Generated):  #83 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Generated and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Generated, 'Generated', 2)  #83 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #83 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_0[0]  #83 (line in Coconut source)
                _coconut_match_set_name_following = _coconut_match_temp_0[1]  #83 (line in Coconut source)
                _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0:  #83 (line in Coconut source)
            results = _coconut_match_set_name_results  #83 (line in Coconut source)
            following = _coconut_match_set_name_following  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            return (results, following)  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
                _coconut_match_set_name_results = _coconut.unmatched  #85 (line in Coconut source)
                results = _coconut.unmatched  #85 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Ended):  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Ended and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Ended, 'Ended', 1)  #85 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                    _coconut_match_set_name_results = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_0:  #85 (line in Coconut source)
                results = _coconut_match_set_name_results  #85 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
                return (results, None)  #86 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
            return None  #88 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Generator": lambda: Generator, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3, "T": lambda: T})  #81 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(step, gen)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lengths)  #78 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #93 (line in Coconut source)

def language(gen: Generator[_coconut_typevar_A_4]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_4, T.List[T.Any]])]:  #93 (line in Coconut source)
    """
    language :: Generator t a -> [(a, [t])]
    -- everything, with what it matches; it's found as it's asked for, since
    --  there can be no end to it
    """  #98 (line in Coconut source)
    return flatten((results() for results in _lengths(gen)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(language)  #93 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #102 (line in Coconut source)

def upTo(length: int, gen: Generator[_coconut_typevar_A_5]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_5, T.List[T.Any]])]:  #102 (line in Coconut source)
    """
    upTo :: Int -> Generator t a -> [(a, [t])]
    -- everything that matches at most this many tokens
    """  #106 (line in Coconut source)
    return [x for results in _coconut_iter_getitem(_lengths(gen), _coconut.slice(None, max(length + 1, 0))) for x in results()]  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upTo)  #102 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #110 (line in Coconut source)

def exactly(length: int, gen: Generator[_coconut_typevar_A_6]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_6, T.List[T.Any]])]:  #110 (line in Coconut source)
    """
    exactly :: Int -> Generator t a -> [(a, [t])]
    """  #113 (line in Coconut source)
    return (  #114 (line in Coconut source)
        [x for results in _coconut_iter_getitem(_lengths(gen), _coconut.slice(length, length + 1)) for x in results()]  #115 (line in Coconut source)
        if length >= 0  #116 (line in Coconut source)
        else [])  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exactly)  #110 (line in Coconut source)


__all__ = [  #121 (line in Coconut source)
    "Result",  #122 (line in Coconut source)
    "generator",  #123 (line in Coconut source)
    "language",  #124 (line in Coconut source)
    "upTo",  #125 (line in Coconut source)
    "exactly",  #126 (line in Coconut source)
    "Generator",  #127 (line in Coconut source)
    "Ended",  #128 (line in Coconut source)
    "Generated"]  #129 (line in Coconut source)
