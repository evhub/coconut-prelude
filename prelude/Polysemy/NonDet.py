#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7da814b3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Polysemy/NonDet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.NonDet (from the polysemy package): an effect for having several
results, or none, which are what empty and alt are in a Sem.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #10 (line in Coconut source)
from prelude.Polysemy.Error import catch  #11 (line in Coconut source)
from prelude.Polysemy.Error import throw  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #12 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #12 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #12 (line in Coconut source)
from prelude.Polysemy.Internal import Union  #12 (line in Coconut source)
from prelude.Polysemy.Internal import fill  #12 (line in Coconut source)
from prelude.Polysemy.Internal import forward  #12 (line in Coconut source)
from prelude.Polysemy.Internal import interpretH  #12 (line in Coconut source)
from prelude.Polysemy.Internal import isFor  #12 (line in Coconut source)
from prelude.Polysemy.Internal import past  #12 (line in Coconut source)
from prelude.Polysemy.Internal import runT  #12 (line in Coconut source)
from prelude.Polysemy.Internal import stepping  #12 (line in Coconut source)
from prelude.Polysemy.Internal import weave  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
class NonDet(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data NonDet m a
      = Empty
      | Choose (m a) (m a)
    """  #33 (line in Coconut source)


class Empty(_coconut.collections.namedtuple("Empty", ()), NonDet[T.Any]):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)

class Choose(_coconut.NamedTuple("Choose", [("left", 'Action[T.Any]'), ("right", 'Action[T.Any]')]), NonDet[T.Any]):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('left', 'right')  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        left: Action[T.Any]  #37 (line in Coconut source)
        right: Action[T.Any]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #37 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #37 (line in Coconut source)
        __iter_getitem__ = None  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _each(func: _coconut.typing.Callable[[T.Any], Sem[T.Any]], xs: _coconut.typing.Sequence[T.Any], done: _coconut.typing.Sequence[T.Any]=()) -> Sem[_coconut.typing.Sequence[T.Any]]:  #40 (line in Coconut source)
    """Each of the results from each of xs, one after another."""  #41 (line in Coconut source)
    if xs:  #44 (line in Coconut source)
        return _coconut_tail_call_of(func(xs[0]).__bind__)(lambda ys: _each(func, xs[1:], [*done, *ys]))  #43 (line in Coconut source)
    return _coconut_tail_call_of(Sem.__pure__)([*done,])  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #40 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def runNonDet(m: Action[_coconut_typevar_A_1]) -> Sem[_coconut.typing.Sequence[_coconut_typevar_A_1]]:  #49 (line in Coconut source)
    """
    runNonDet :: Alternative f => Sem (NonDet ': r) a -> Sem r (f a)
    -- all of the results, as a list
    """  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _coconut_where_step_0(op: Union, rest: _coconut.typing.Callable[[T.Any], Sem[T.Any]]) -> Sem[T.Any]:  #55 (line in Coconut source)
        if not isFor(NonDet, op):  #56 (line in Coconut source)
            return _coconut_tail_call_of(forward(weave(  #57 (line in Coconut source)
                [(),], (lambda ms: _each(runNonDet, ms)), listToMaybe, past(NonDet, op)  #58 (line in Coconut source)
                )).__bind__)(_coconut_partial(_each, _coconut_base_compose(rest, (runNonDet, 0, False))))  #59 (line in Coconut source)
        weaving = op.weaving  #60 (line in Coconut source)
        operation: _coconut.typing.Union[Empty, Choose] = weaving.weaveEffect  #61 (line in Coconut source)

        @_coconut_tco  #63 (line in Coconut source)
        def branch(m: Action[T.Any]) -> Sem[T.Any]:  #63 (line in Coconut source)
            return _coconut_tail_call_of(runNonDet)(  #64 (line in Coconut source)
                weaving.weaveDistrib(fill(weaving.weaveState, m)).__bind__(  #65 (line in Coconut source)
                    lambda x: rest(weaving.weaveResult(x))))  #66 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(branch, None, lambda: {"Action": lambda: Action, "T": lambda: T, "Sem": lambda: Sem})  #63 (line in Coconut source)


        _coconut_case_match_to_0 = operation  #70 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #71 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Empty):  #71 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Empty, 'Empty', 0)  #71 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #71 (line in Coconut source)
                _coconut_case_match_check_0 = True  #71 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
            return _coconut_tail_call_of(Sem.__pure__)([])  #72 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #73 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #73 (line in Coconut source)
                left = _coconut.unmatched  #73 (line in Coconut source)
                right = _coconut.unmatched  #73 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Choose):  #73 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Choose, 'Choose', 2)  #73 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #73 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_1[0]  #73 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_1[1]  #73 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_case_match_check_0:  #73 (line in Coconut source)
                left = _coconut_match_set_name_left  #73 (line in Coconut source)
                right = _coconut_match_set_name_right  #73 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
                return _coconut_tail_call_of(branch(left).__bind__)(  #74 (line in Coconut source)
                    lambda xs: branch(right).__fmap__(lambda ys: [*xs, *ys]))  #75 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Empty) or _coconut.isinstance(_coconut_case_match_to_0, Choose):  #70 (line in Coconut source)
                    _coconut.match_already_handled()  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #70 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #70 (line in Coconut source)
                assert not _coconut.isinstance(operation, (Empty, Choose))  #70 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"Union": lambda: Union, "_coconut": lambda: _coconut, "T": lambda: T, "Sem": lambda: Sem})  #55 (line in Coconut source)


    return _coconut_tail_call_of(stepping)(lambda x: Sem.__pure__([x,]), _coconut_where_step_0, m)  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNonDet)  #49 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def runNonDetMaybe(m: Action[_coconut_typevar_A_2]) -> Sem[Maybe[_coconut_typevar_A_2]]:  #79 (line in Coconut source)
    """
    runNonDetMaybe :: Sem (NonDet ': r) a -> Sem r (Maybe a)
    -- the first result: a choice's second branch only runs if its first one
    --  fails, and once one of them has succeeded, the other isn't tried
    """  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _coconut_where_step_1(op: Union, rest: _coconut.typing.Callable[[T.Any], Sem[T.Any]]) -> Sem[T.Any]:  #86 (line in Coconut source)
        goes_on = _coconut_partial(maybe, Sem.__pure__(nothing), _coconut_base_compose(rest, (runNonDetMaybe, 0, False)))  #87 (line in Coconut source)
        if not isFor(NonDet, op):  #88 (line in Coconut source)
            return _coconut_tail_call_of(forward(weave(  #89 (line in Coconut source)
                Just(()),  #90 (line in Coconut source)
                _coconut_partial(maybe, Sem.__pure__(nothing), runNonDetMaybe),  #91 (line in Coconut source)
                ident,  #92 (line in Coconut source)
                past(NonDet, op)  #93 (line in Coconut source)
                )).__bind__)(goes_on)  #94 (line in Coconut source)
        weaving = op.weaving  #95 (line in Coconut source)
        operation: _coconut.typing.Union[Empty, Choose] = weaving.weaveEffect  #96 (line in Coconut source)

        @_coconut_tco  #98 (line in Coconut source)
        def branch(m: Action[T.Any]) -> Sem[T.Any]:  #98 (line in Coconut source)
            return _coconut_tail_call_of(runNonDetMaybe)(weaving.weaveDistrib(fill(weaving.weaveState, m)))  #99 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(branch, None, lambda: {"Action": lambda: Action, "T": lambda: T, "Sem": lambda: Sem})  #98 (line in Coconut source)


        finished = _coconut_base_compose(_coconut_partial(fmap, weaving.weaveResult), (goes_on, 0, False))  #101 (line in Coconut source)
        _coconut_case_match_to_1 = operation  #102 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #103 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Empty):  #103 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_1, Empty, 'Empty', 0)  #103 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #103 (line in Coconut source)
                _coconut_case_match_check_1 = True  #103 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #103 (line in Coconut source)
            return _coconut_tail_call_of(Sem.__pure__)(nothing)  #104 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #105 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #105 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #105 (line in Coconut source)
                left = _coconut.unmatched  #105 (line in Coconut source)
                right = _coconut.unmatched  #105 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Choose):  #105 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_1, Choose, 'Choose', 2)  #105 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #105 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_3[0]  #105 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_3[1]  #105 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_case_match_check_1:  #105 (line in Coconut source)
                left = _coconut_match_set_name_left  #105 (line in Coconut source)
                right = _coconut_match_set_name_right  #105 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #105 (line in Coconut source)
                return _coconut_tail_call_of(branch(left).__bind__)(  #106 (line in Coconut source)
                    lambda x: branch(right).__bind__(  #107 (line in Coconut source)
                        finished  #108 (line in Coconut source)
                    ) if x == Nothing() else finished(x))  #109 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Empty) or _coconut.isinstance(_coconut_case_match_to_1, Choose):  #102 (line in Coconut source)
                    _coconut.match_already_handled()  #102 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #102 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #102 (line in Coconut source)
                assert not _coconut.isinstance(operation, (Empty, Choose))  #102 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_1, None, lambda: {"Union": lambda: Union, "_coconut": lambda: _coconut, "T": lambda: T, "Sem": lambda: Sem})  #86 (line in Coconut source)


    return _coconut_tail_call_of(stepping)(lambda x: Sem.__pure__(Just(x)), _coconut_where_step_1, m)  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNonDetMaybe)  #79 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def nonDetToError(err: T.Any, m: Action[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #113 (line in Coconut source)
    """
    nonDetToError :: Member (Error e) r => e -> Sem (NonDet ': r) a -> Sem r a
    -- empty throws an error, and a choice's second branch runs if its first
    --  one throws anything
    """  #118 (line in Coconut source)
    _coconut_where_go_0 = _coconut_partial(nonDetToError, err)  #120 (line in Coconut source)

    if TYPE_CHECKING:  #122 (line in Coconut source)
        @_coconut_tco  #122 (line in Coconut source)
        def _coconut_where_handler_0(op: _coconut.typing.Union[Empty, Choose]) -> Sem[T.Any]:  #122 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #122 (line in Coconut source)
                if _coconut.isinstance(op, Empty) or _coconut.isinstance(op, Choose):  #122 (line in Coconut source)
                    pass  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut.match_must_be_total(op)  #122 (line in Coconut source)
            if _coconut.isinstance(op, Empty):  #124 (line in Coconut source)
                return throw(err)  #124 (line in Coconut source)
            if _coconut.isinstance(op, Choose):  #125 (line in Coconut source)
                left = op.left  #125 (line in Coconut source)
                right = op.right  #125 (line in Coconut source)
                return runT(left).__bind__(lambda first: runT(right).__bind__(  #126 (line in Coconut source)
                    lambda second: catch(_coconut_where_go_0(first), lambda _: _coconut_where_go_0(second))))  #127 (line in Coconut source)


            raise _coconut.NotImplementedError  #122 (line in Coconut source)
    else:  #122 (line in Coconut source)
        @_coconut_tco  #122 (line in Coconut source)
        @_coconut_match_params('1 op', {"op": '_coconut.typing.Union[Empty, Choose]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "Empty": lambda: Empty, "Choose": lambda: Choose, "Sem": lambda: Sem, "T": lambda: T})  #122 (line in Coconut source)
        def _coconut_where_handler_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
            if not _coconut_match_check_0:  #124 (line in Coconut source)
                if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Empty):  #124 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Empty, 'Empty', 0)  #124 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_match_check_0:  #124 (line in Coconut source)

                    return _coconut_tail_call_of(throw)(err)  #124 (line in Coconut source)

            if not _coconut_match_check_0:  #125 (line in Coconut source)
                if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #125 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Choose):  #125 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Choose, 'Choose', 2)  #125 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #125 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_7[0]  #125 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_7[1]  #125 (line in Coconut source)
                            if not _coconut_match_kwargs:  #125 (line in Coconut source)
                                _coconut_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    left = _coconut_match_set_name_left  #125 (line in Coconut source)
                    right = _coconut_match_set_name_right  #125 (line in Coconut source)

                    return _coconut_tail_call_of(runT(left).__bind__)(lambda first: runT(right).__bind__(  #126 (line in Coconut source)
                        lambda second: catch(_coconut_where_go_0(first), lambda _: _coconut_where_go_0(second))))  #127 (line in Coconut source)



            if _coconut_match_check_0 is False:  #122 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def handler', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




    return _coconut_tail_call_of(interpretH)(NonDet, _coconut_where_handler_0, m)  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonDetToError)  #113 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "NonDet",  #132 (line in Coconut source)
    "Empty",  #133 (line in Coconut source)
    "Choose",  #134 (line in Coconut source)
    "runNonDet",  #135 (line in Coconut source)
    "runNonDetMaybe",  #136 (line in Coconut source)
    "nonDetToError"]  #137 (line in Coconut source)
