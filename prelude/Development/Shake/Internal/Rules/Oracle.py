#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa8b562d0

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../../prelude-source/Development/Shake/Internal/Rules/Oracle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Rules.Oracle: questions that rules can ask, and
that they run again for if the answer changes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.Data.Binary import decode  #10 (line in Coconut source)
from prelude.Data.Binary import encode  #10 (line in Coconut source)
from prelude.Data.Hashable import hash  #11 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BinaryOp  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedNothing  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeDiff  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ChangedRecomputeSame  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunDependenciesSame  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunMode  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RunResult  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import addBuiltinRuleAt  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ruleLocation  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import apply1  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getShakeOptionsRules  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import noLint  #12 (line in Coconut source)
from prelude.Development.Shake.Internal.History import historyLoad  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.History import historySave  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #30 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import RebuildLater  #31 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import shakeRebuildApply  #31 (line in Coconut source)


def _answer_type(tp: type) -> T.Any:  #34 (line in Coconut source)
    """The A of the RuleResult[A] that a type of questions is made from."""  #35 (line in Coconut source)
    return next((  #36 (line in Coconut source)
        T.get_args(base)[0]  #37 (line in Coconut source)
        for cls in tp.__mro__ for base in getattr(  #38 (line in Coconut source)
            cls, "__orig_bases__", ()  #39 (line in Coconut source)
        ) if T.get_origin(base) is RuleResult)  #40 (line in Coconut source)
        , T.Any)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_type)  #34 (line in Coconut source)


class _coconut_union__Flavor(_coconut.union_base):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Norm], _coconut.typing.Type[_Cache], _coconut.typing.Type[_Hash]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Flavor]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('_Norm', '_Cache', '_Hash')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Flavor = _coconut.class_named(_coconut_py_str('_Flavor'))(_coconut_union__Flavor)  #44 (line in Coconut source)
class _Norm(_coconut_union__Flavor, _coconut.collections.namedtuple("_Norm", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class _Cache(_coconut_union__Flavor, _coconut.collections.namedtuple("_Cache", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class _Hash(_coconut_union__Flavor, _coconut.collections.namedtuple("_Hash", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)



if TYPE_CHECKING:  #44 (line in Coconut source)
    _Flavor: _coconut.typing.TypeAlias = _Norm | _Cache | _Hash  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union__Flavor.__union_variants__ = (_Norm, _Cache, _Hash)  #44 (line in Coconut source)
    _coconut_union__Flavor.__union__ = _coconut_union__Flavor  #44 (line in Coconut source)
    _Flavor = _coconut_union__Flavor  #44 (line in Coconut source)

_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def _add(  #50 (line in Coconut source)
    flavor: _Flavor,  #51 (line in Coconut source)
    tp: type[_coconut_typevar_Q_0],  #52 (line in Coconut source)
    act: _coconut.typing.Callable[[_coconut_typevar_Q_0], Action[_coconut_typevar_A_0]]  #53 (line in Coconut source)
    ) -> Rules[_coconut.typing.Callable[[_coconut_typevar_Q_0], Action[_coconut_typevar_A_0]]]:  #54 (line in Coconut source)
    _coconut_where_location_0 = ruleLocation()  #65 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(  #64 (line in Coconut source)
        (bind)(getShakeOptionsRules, (lambda opts: addBuiltinRuleAt(  #55 (line in Coconut source)
        _coconut_where_location_0,  #56 (line in Coconut source)
        tp,  #57 (line in Coconut source)
        BinaryOp(encode, _coconut_partial(decode, tp)),  #58 (line in Coconut source)
        noLint,  #59 (line in Coconut source)
        lambda _, answer: Just(encode(answer)),  #60 (line in Coconut source)
        _coconut_partial(_run,  #61 (line in Coconut source)
            flavor, _answer_type(tp), act, shakeRebuildApply(opts, "") == RebuildLater())))),  #62 (line in Coconut source)
        pure(askOracle))  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #50 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def _run(flavor: _Flavor, tp: T.Any, act: _coconut.typing.Callable[[T.Any], Action[T.Any]], later: bool, question: T.Any, old: Maybe[bytes], mode: RunMode) -> Action[RunResult[T.Any]]:  #68 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #78 (line in Coconut source)
            _coconut_case_tp_0 = tp  #78 (line in Coconut source)
            _coconut_case_old_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #78 (line in Coconut source)
            if (later  #79 (line in Coconut source)
                and flavor != _Hash()  #80 (line in Coconut source)
                or flavor == _Cache()  #81 (line in Coconut source)
                and mode == RunDependenciesSame()):  #82 (line in Coconut source)
                return pure(RunResult(ChangedNothing(), _coconut_case_old_0, decode(_coconut_case_tp_0, _coconut_case_old_0)))  #83 (line in Coconut source)
        if _coconut.isinstance(flavor, _Cache):  #84 (line in Coconut source)
            return (bind)(historyLoad(0), _coconut_lambda_partial(maybe,  #84 (line in Coconut source)
                (bind)(act(question),  #85 (line in Coconut source)
                    (lambda answer: (fmap)(  #86 (line in Coconut source)
                        lambda _: _answered(old, encode(answer), answer),  #87 (line in Coconut source)
                    historySave(0, encode(answer))))),  #86 (line in Coconut source)
                lambda kept: pure(_answered(old, kept, decode(tp, kept)))))  #90 (line in Coconut source)
        return (fmap)(lambda answer: _answered(  #92 (line in Coconut source)
            old, _hashed(answer) if flavor == _Hash() else encode(answer), answer),  #101 (line in Coconut source)
            act(question))  #100 (line in Coconut source)


else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('0 flavor, tp, act, later, question, old, mode', {"flavor": '_Flavor', "tp": 'T.Any', "act": '_coconut.typing.Callable[[T.Any], Action[T.Any]]', "later": 'bool', "question": 'T.Any', "old": 'Maybe[bytes]', "mode": 'RunMode', "return": 'Action[RunResult[T.Any]]'})  #68 (line in Coconut source)
    def _run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (6 <= _coconut_match_args_len <= 7) and ("flavor" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs) and ("later" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 6) != ("mode" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_set_name_flavor = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #78 (line in Coconut source)
                _coconut_match_set_name_later = _coconut_match_args[3]  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[5]  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("mode")  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #78 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_temp_1  #78 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_2[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #78 (line in Coconut source)
                        _coconut_match_check_0 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                flavor = _coconut_match_set_name_flavor  #78 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #78 (line in Coconut source)
                later = _coconut_match_set_name_later  #78 (line in Coconut source)
                old = _coconut_match_set_name_old  #78 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #78 (line in Coconut source)
                if (later  #79 (line in Coconut source)
                    and flavor != _Hash()  #80 (line in Coconut source)
                    or flavor == _Cache()  #81 (line in Coconut source)
                    and mode == RunDependenciesSame()):  #82 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(RunResult(ChangedNothing(), old, decode(tp, old)))  #83 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (_coconut_match_args_len == 7) and ("tp" not in _coconut_match_kwargs) and ("act" not in _coconut_match_kwargs) and ("question" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #84 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_args[2]  #84 (line in Coconut source)
                _coconut_match_set_name_question = _coconut_match_args[4]  #84 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[5]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Cache):  #84 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Cache and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, _Cache, '_Cache', 0)  #84 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #84 (line in Coconut source)
                act = _coconut_match_set_name_act  #84 (line in Coconut source)
                question = _coconut_match_set_name_question  #84 (line in Coconut source)
                old = _coconut_match_set_name_old  #84 (line in Coconut source)

                return _coconut_tail_call_of((bind))(historyLoad(0), _coconut_lambda_partial(maybe,  #84 (line in Coconut source)
                    (bind)(act(question),  #85 (line in Coconut source)
                        (lambda answer: (fmap)(  #86 (line in Coconut source)
                            lambda _: _answered(old, encode(answer), answer),  #87 (line in Coconut source)
                        historySave(0, encode(answer))))),  #86 (line in Coconut source)
                    lambda kept: pure(_answered(old, kept, decode(tp, kept)))))  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (_coconut_match_args_len == 7) and ("flavor" not in _coconut_match_kwargs) and ("act" not in _coconut_match_kwargs) and ("question" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_flavor = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_args[2]  #92 (line in Coconut source)
                _coconut_match_set_name_question = _coconut_match_args[4]  #92 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[5]  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                flavor = _coconut_match_set_name_flavor  #92 (line in Coconut source)
                act = _coconut_match_set_name_act  #92 (line in Coconut source)
                question = _coconut_match_set_name_question  #92 (line in Coconut source)
                old = _coconut_match_set_name_old  #92 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda answer: _answered(  #100 (line in Coconut source)
                    old, _hashed(answer) if flavor == _Hash() else encode(answer), answer),  #101 (line in Coconut source)
                    act(question))  #100 (line in Coconut source)



        if not _coconut_match_check_0:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #68 (line in Coconut source)




@_coconut_tco  #105 (line in Coconut source)
def _hashed(answer: T.Any) -> bytes:  #105 (line in Coconut source)
    return _coconut_tail_call_of(encode)(hash(answer))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashed)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _answered(old: Maybe[bytes], kept: bytes, answer: T.Any) -> RunResult[T.Any]:  #108 (line in Coconut source)
    return _coconut_tail_call_of(RunResult)(  #109 (line in Coconut source)
        ChangedRecomputeSame() if old == Just(kept) else ChangedRecomputeDiff(),  #110 (line in Coconut source)
        kept,  #111 (line in Coconut source)
        answer)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answered)  #108 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def addOracle(  #116 (line in Coconut source)
    tp: type[RuleResult[_coconut_typevar_A_1]],  #117 (line in Coconut source)
    act: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_1]]  #118 (line in Coconut source)
    ) -> Rules[_coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_1]]]:  #119 (line in Coconut source)
    """
    addOracle :: (RuleResult q ~ a, ShakeValue q, ShakeValue a) => (q -> Action a) -> Rules (q -> Action a)
    -- a question for things that aren't files, such as a compiler's version:
    --  tp is the type of question, whose base class says what the answers
    --  are. It's asked again in every build that needs it, and rules that used
    --  the answer only run again if it's different:
    --  data GccVersion() from RuleResult[str]
    --  addOracle(GccVersion, _ => cmd(Stdout, "gcc --version"))
    --  -- and in a rule: askOracle(GccVersion())
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_Norm(), tp, act)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addOracle)  #116 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def addOracleCache(  #133 (line in Coconut source)
    tp: type[RuleResult[_coconut_typevar_A_2]],  #134 (line in Coconut source)
    act: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_2]]  #135 (line in Coconut source)
    ) -> Rules[_coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_2]]]:  #136 (line in Coconut source)
    """
    addOracleCache :: (RuleResult q ~ a, ShakeValue q, ShakeValue a) => (q -> Action a) -> Rules (q -> Action a)
    -- addOracle, for something that only has to be done again if what act
    --  needed has changed
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_Cache(), tp, act)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addOracleCache)  #133 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def addOracleHash(  #145 (line in Coconut source)
    tp: type[RuleResult[_coconut_typevar_A_3]],  #146 (line in Coconut source)
    act: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_3]]  #147 (line in Coconut source)
    ) -> Rules[_coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_3]]]:  #148 (line in Coconut source)
    """
    addOracleHash :: (RuleResult q ~ a, ShakeValue q, ShakeValue a) => (q -> Action a) -> Rules (q -> Action a)
    -- addOracle, but only a hash of the answer is kept, for ones that are large
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_add)(_Hash(), tp, act)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addOracleHash)  #145 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def askOracle(question: RuleResult[_coconut_typevar_A_4]) -> Action[_coconut_typevar_A_4]:  #156 (line in Coconut source)
    """
    askOracle :: (RuleResult q ~ a, ShakeValue q, ShakeValue a) => q -> Action a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(apply1)(question)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(askOracle)  #156 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def askOracles(questions: _coconut.typing.Sequence[RuleResult[_coconut_typevar_A_5]]) -> Action[T.List[_coconut_typevar_A_5]]:  #163 (line in Coconut source)
    """
    askOracles :: (RuleResult q ~ a, ShakeValue q, ShakeValue a) => [q] -> Action [a]
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(apply)(questions)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(askOracles)  #163 (line in Coconut source)


__all__ = [  #170 (line in Coconut source)
    "addOracle",  #171 (line in Coconut source)
    "addOracleCache",  #172 (line in Coconut source)
    "addOracleHash",  #173 (line in Coconut source)
    "askOracle",  #174 (line in Coconut source)
    "askOracles"]  #175 (line in Coconut source)
