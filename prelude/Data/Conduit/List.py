#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d2040f5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Conduit/List.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.List: the conduits that work on one input at a time, named after
the functions of Data.List. Import it qualified.

Data.Conduit.Combinators has most of these too, sometimes with a different
meaning: this module's take is a sink that returns a list, and its fold is a
left fold.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

import prelude.Data.Conduit.Combinators as _C  #12 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import Conduit  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import Sink  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import SealedConduitT  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import Source  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import await_  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import fuse  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import leftover  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import runConduitPure  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import unconsEitherM  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import unconsM  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _Action  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _await_with  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _cells  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _done  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _maybe_do  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _next_output  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _Return  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _Then  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _Under  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit import _Yield  # NOQA (some are re-exported)  #15 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMap  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concat  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMapAccum  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMapAccumM  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import concatMapM  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import drop  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import enumFromTo  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import filter  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldM  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldMap  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import foldMapM  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import head  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import iterate  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import iterM  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import map  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapM  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import mapM_  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import peek  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import replicate  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import replicateM  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkNull  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import unfold  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _gather  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _on_input  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _run  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _then  # NOQA (some are re-exported)  #39 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #69 (line in Coconut source)

sourceList = yieldMany  #71 (line in Coconut source)

#: sourceNull :: Monad m => ConduitT i o m ()
sourceNull: Source[T.Any] = _done  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: consume :: Monad m => ConduitT a o m [a]
consume: Sink[T.Any, T.List[T.Any]] = sinkList  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

fold = _C.foldl  #79 (line in Coconut source)

mapFoldable = concatMap  #81 (line in Coconut source)
mapFoldableM = concatMapM  #82 (line in Coconut source)

isolate = _C.take  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def unfoldEither(  #87 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]],  #88 (line in Coconut source)
    state: T.Any  #89 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, T.Any]:  #90 (line in Coconut source)
    """
    unfoldEither :: Monad m => (b -> Either r (a, b)) -> b -> ConduitT i a m r
    -- unfold, with a result at the end
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_unfolding)(_coconut_partial(unfoldEither, func), func(state))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldEither)  #87 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def unfoldEitherM(func: _coconut.typing.Callable[[T.Any], T.Any], state: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #98 (line in Coconut source)
    """
    unfoldEitherM :: Monad m => (b -> m (Either r (a, b))) -> b -> ConduitT i a m r
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_run)(func(state), _coconut_partial(_unfolding, _coconut_partial(unfoldEitherM, func)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldEitherM)  #98 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _unfolding(go_on: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> ConduitT[T.Any, T.Any, T.Any]:  #105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #105 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #105 (line in Coconut source)
                pass  #105 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #105 (line in Coconut source)
                _coconut.match_unhandled(result)  #105 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #105 (line in Coconut source)
                    pass  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(result)  #105 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #110 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #110 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            state = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            return _then(_Yield(_coconut_case_x_0), lambda: go_on(state))  #110 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #111 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #111 (line in Coconut source)
            return _Return(_coconut_case_x_1)  #111 (line in Coconut source)


        raise _coconut.NotImplementedError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('2 go_on, result', {"go_on": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": 'ConduitT[T.Any, T.Any, T.Any]'})  #105 (line in Coconut source)
    def _unfolding(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("go_on" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #110 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #110 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #110 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #110 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #110 (line in Coconut source)
                            _coconut_match_set_name_state = _coconut_match_temp_2[1]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)
                state = _coconut_match_set_name_state  #110 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #110 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(go_on, Right((x, state)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                return _coconut_tail_call_of(_then)(_Yield(x), lambda: go_on(state))  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #111 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #111 (line in Coconut source)
                        _coconut_match_check_0 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Left, 'Left', 1, ())  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(x)  #111 (line in Coconut source)



        if not _coconut_match_check_0:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolding', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #105 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def unfoldM(func: _coconut.typing.Callable[[T.Any], T.Any], state: T.Any) -> Source[T.Any]:  #114 (line in Coconut source)
    """
    unfoldM :: Monad m => (b -> m (Maybe (a, b))) -> b -> ConduitT i a m ()
    """  #117 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_then(_Yield(x), lambda: unfoldM(func, new_state))) for [x, new_state] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #121 (line in Coconut source)
    else:  #118 (line in Coconut source)
        @_coconut_tco  #118 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #118 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #118 (line in Coconut source)
                _coconut_match_set_name_new_state = _coconut.unmatched  #118 (line in Coconut source)
                x = _coconut.unmatched  #121 (line in Coconut source)
                new_state = _coconut.unmatched  #121 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, new_state))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #118 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, new_state))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #118 (line in Coconut source)
            _coconut_match_set_name_new_state = _coconut_match_temp_5[1]  #118 (line in Coconut source)
            if _coconut_match_kwargs:  #118 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, new_state))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
            x = _coconut_match_set_name_x  #118 (line in Coconut source)
            new_state = _coconut_match_set_name_new_state  #118 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #118 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, new_state))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)
            return _coconut_tail_call_of(_then)(_Yield(x), lambda: unfoldM(func, new_state))  #121 (line in Coconut source)

    return _coconut_tail_call_of(_run)(  #118 (line in Coconut source)
        func(state),  #119 (line in Coconut source)
        _coconut_lambda_partial(_maybe_do,  #120 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(_then(_Yield(x), lambda: unfoldM(func, new_state))) for [x, new_state] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldM)  #114 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def uncons(  #126 (line in Coconut source)
    source: SealedConduitT[T.Any, T.Any, Unit]  #127 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[T.Any, SealedConduitT[T.Any, T.Any, Unit]])]:  #128 (line in Coconut source)
    """
    uncons :: SealedConduitT () o Identity () -> Maybe (o, SealedConduitT () o Identity ())
    -- the first output of a source that has no effects, and the rest of it
    """  #132 (line in Coconut source)
    _coconut_case_match_to_0 = unconsEither(source)  #133 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #134 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #134 (line in Coconut source)
        x = _coconut.unmatched  #134 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #134 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #134 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #134 (line in Coconut source)
            _coconut_case_match_check_0 = True  #134 (line in Coconut source)
    if _coconut_case_match_check_0:  #134 (line in Coconut source)
        x = _coconut_match_set_name_x  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #135 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #135 (line in Coconut source)
                _coconut_case_match_check_0 = True  #135 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
            return nothing  #135 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #133 (line in Coconut source)
                _coconut.match_already_handled()  #133 (line in Coconut source)
            else:  #133 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #133 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #133 (line in Coconut source)

    raise _coconut_MatchError('match unconsEither(source):', _coconut_case_match_to_0)  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #126 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def unconsEither(  #138 (line in Coconut source)
    source: SealedConduitT[T.Any, T.Any, T.Any]  #139 (line in Coconut source)
    ) -> Either[T.Any, (_coconut.typing.Tuple[T.Any, SealedConduitT[T.Any, T.Any, T.Any]])]:  #140 (line in Coconut source)
    """
    unconsEither :: SealedConduitT () o Identity r -> Either r (o, SealedConduitT () o Identity r)
    -- uncons, with the source's result if it has ended
    """  #144 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #147 (line in Coconut source)
    else:  #145 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #145 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #145 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #145 (line in Coconut source)
                x = _coconut.unmatched  #147 (line in Coconut source)
                rest = _coconut.unmatched  #147 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #145 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #145 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #145 (line in Coconut source)
            if _coconut_match_kwargs:  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            x = _coconut_match_set_name_x  #145 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #145 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #145 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
            return (x, SealedConduitT(rest))  #147 (line in Coconut source)

    return _coconut_tail_call_of(runConduitPure)(  #145 (line in Coconut source)
        _next_output(source.conduit).__fmap__(  #146 (line in Coconut source)
            _coconut.operator.methodcaller("__fmap__", ((lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsEither)  #138 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def take(n: int) -> Sink[T.Any, T.List[T.Any]]:  #152 (line in Coconut source)
    """
    take :: Monad m => Int -> ConduitT a o m [a]
    -- a list of the next n inputs. (isolate passes them on.)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_gather)(ident, n, ())  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #152 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[_coconut_typevar_B_0]]) -> Conduit[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #160 (line in Coconut source)
    """
    mapMaybe :: Monad m => (a -> Maybe b) -> ConduitT a b m ()
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(_coconut_base_compose(func, (_coconut_partial(_maybe_do, _Yield), 0, False)))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, T.Any]:  #167 (line in Coconut source)
    """
    mapMaybeM :: Monad m => (a -> m (Maybe b)) -> ConduitT a b m ()
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _run(func(x), _coconut_partial(_maybe_do, _Yield)))  #171 (line in Coconut source)


#: catMaybes :: Monad m => ConduitT (Maybe a) a m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #167 (line in Coconut source)


catMaybes: Conduit[Maybe[T.Any], T.Any] = mapMaybe(ident)  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def mapAccum(func: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_B_1])], state: _coconut_typevar_S_0) -> ConduitT[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_S_0]:  #178 (line in Coconut source)
    """
    mapAccum :: Monad m => (a -> s -> (s, b)) -> s -> ConduitT a b m s
    -- func(x, state) gives the new state and an output; the result is the
    --  last state
    """  #183 (line in Coconut source)
    if TYPE_CHECKING:  #185 (line in Coconut source)
        @_coconut_tco  #185 (line in Coconut source)
        def _coconut_where_go_on_0(x: Maybe[T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #185 (line in Coconut source)

            _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #187 (line in Coconut source)
                _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #187 (line in Coconut source)
                @_coconut_tco  #187 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #187 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
                    if TYPE_CHECKING:  #187 (line in Coconut source)
                        _coconut_match_set_name_new_state = _coconut.unmatched  #187 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #187 (line in Coconut source)
                        new_state = _coconut.unmatched  #188 (line in Coconut source)
                        y = _coconut.unmatched  #188 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #187 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #187 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #187 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
                    _coconut_match_set_name_new_state = _coconut_match_temp_9[0]  #187 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_9[1]  #187 (line in Coconut source)
                    if _coconut_match_kwargs:  #187 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
                    new_state = _coconut_match_set_name_new_state  #187 (line in Coconut source)
                    y = _coconut_match_set_name_y  #187 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #187 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new_state, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)
                    return _coconut_tail_call_of(_then)(_Yield(y), lambda: mapAccum(func, new_state))  #188 (line in Coconut source)

                return ((_coconut_lambda_2))(func(_coconut_case_x_2, state))  #187 (line in Coconut source)
            return _Return(state)  #190 (line in Coconut source)


    else:  #185 (line in Coconut source)
        @_coconut_tco  #185 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": 'ConduitT[T.Any, T.Any, T.Any]'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "ConduitT": lambda: ConduitT})  #185 (line in Coconut source)
        def _coconut_where_go_on_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #185 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
            if not _coconut_match_check_1:  #187 (line in Coconut source)
                if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #187 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #187 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_1 = True  #187 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #187 (line in Coconut source)
                            _coconut_match_check_1 = None  #187 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #187 (line in Coconut source)
                if _coconut_match_check_1:  #187 (line in Coconut source)
                    x = _coconut_match_set_name_x  #187 (line in Coconut source)

                    @_coconut_tco  #187 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #187 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
                        if TYPE_CHECKING:  #187 (line in Coconut source)
                            _coconut_match_set_name_new_state = _coconut.unmatched  #187 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut.unmatched  #187 (line in Coconut source)
                            new_state = _coconut.unmatched  #188 (line in Coconut source)
                            y = _coconut.unmatched  #188 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #187 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #187 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #187 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
                        _coconut_match_set_name_new_state = _coconut_match_temp_9[0]  #187 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[1]  #187 (line in Coconut source)
                        if _coconut_match_kwargs:  #187 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
                        new_state = _coconut_match_set_name_new_state  #187 (line in Coconut source)
                        y = _coconut_match_set_name_y  #187 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #187 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new_state, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)
                        return _coconut_tail_call_of(_then)(_Yield(y), lambda: mapAccum(func, new_state))  #188 (line in Coconut source)

                    return _coconut_tail_call_of(((_coconut_lambda_2)))(func(x, state))  #187 (line in Coconut source)

            if not _coconut_match_check_1:  #190 (line in Coconut source)
                if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_1 = True  #190 (line in Coconut source)
                if _coconut_match_check_1:  #190 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(state)  #190 (line in Coconut source)



            if not _coconut_match_check_1:  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #185 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_0)  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #178 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def mapAccumM(  #193 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #194 (line in Coconut source)
    state: T.Any  #195 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, T.Any]:  #196 (line in Coconut source)
    """
    mapAccumM :: Monad m => (a -> s -> m (s, b)) -> s -> ConduitT a b m s
    """  #199 (line in Coconut source)
    if TYPE_CHECKING:  #201 (line in Coconut source)
        @_coconut_tco  #201 (line in Coconut source)
        def _coconut_where_go_on_1(x: Maybe[T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #201 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #203 (line in Coconut source)
                _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #203 (line in Coconut source)
                if TYPE_CHECKING:  #204 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_then(  #206 (line in Coconut source)
                            _Yield(y), lambda: mapAccumM(func, new_state))) for  #207 (line in Coconut source)
                        [new_state, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #206 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    @_coconut_tco  #204 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #204 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
                        if TYPE_CHECKING:  #204 (line in Coconut source)
                            _coconut_match_set_name_new_state = _coconut.unmatched  #204 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut.unmatched  #204 (line in Coconut source)
                            new_state = _coconut.unmatched  #204 (line in Coconut source)
                            y = _coconut.unmatched  #204 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #204 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[0]  #204 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #204 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
                        _coconut_match_set_name_new_state = _coconut_match_temp_12[0]  #204 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12[1]  #204 (line in Coconut source)
                        if _coconut_match_kwargs:  #204 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
                        new_state = _coconut_match_set_name_new_state  #204 (line in Coconut source)
                        y = _coconut_match_set_name_y  #204 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #204 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new_state, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)
                        return _coconut_tail_call_of(_then)(  #206 (line in Coconut source)
                                _Yield(y), lambda: mapAccumM(func, new_state))  #207 (line in Coconut source)

                return _run(  #204 (line in Coconut source)
                    func(_coconut_case_x_3, state),  #205 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(_then(  #206 (line in Coconut source)
                        _Yield(y), lambda: mapAccumM(func, new_state))) for  #207 (line in Coconut source)
                    [new_state, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #206 (line in Coconut source)
            return _Return(state)  #210 (line in Coconut source)


    else:  #201 (line in Coconut source)
        @_coconut_tco  #201 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": 'ConduitT[T.Any, T.Any, T.Any]'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "ConduitT": lambda: ConduitT})  #201 (line in Coconut source)
        def _coconut_where_go_on_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #201 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
            if not _coconut_match_check_2:  #203 (line in Coconut source)
                if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #203 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #203 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #203 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #203 (line in Coconut source)
                            if not _coconut_match_kwargs:  #203 (line in Coconut source)
                                _coconut_match_check_2 = True  #203 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #203 (line in Coconut source)
                            _coconut_match_check_2 = None  #203 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #203 (line in Coconut source)
                if _coconut_match_check_2:  #203 (line in Coconut source)
                    x = _coconut_match_set_name_x  #203 (line in Coconut source)

                    if TYPE_CHECKING:  #204 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_then(  #206 (line in Coconut source)
                                _Yield(y), lambda: mapAccumM(func, new_state))) for  #207 (line in Coconut source)
                            [new_state, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #206 (line in Coconut source)
                    else:  #204 (line in Coconut source)
                        @_coconut_tco  #204 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #204 (line in Coconut source)
                        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
                            if TYPE_CHECKING:  #204 (line in Coconut source)
                                _coconut_match_set_name_new_state = _coconut.unmatched  #204 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut.unmatched  #204 (line in Coconut source)
                                new_state = _coconut.unmatched  #204 (line in Coconut source)
                                y = _coconut.unmatched  #204 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #204 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_args[0]  #204 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #204 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
                            _coconut_match_set_name_new_state = _coconut_match_temp_12[0]  #204 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_12[1]  #204 (line in Coconut source)
                            if _coconut_match_kwargs:  #204 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((new_state, y))', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)
                            new_state = _coconut_match_set_name_new_state  #204 (line in Coconut source)
                            y = _coconut_match_set_name_y  #204 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #204 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new_state, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)
                            return _coconut_tail_call_of(_then)(  #206 (line in Coconut source)
                                    _Yield(y), lambda: mapAccumM(func, new_state))  #207 (line in Coconut source)

                    return _coconut_tail_call_of(_run)(  #204 (line in Coconut source)
                        func(x, state),  #205 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([(_then(  #206 (line in Coconut source)
                            _Yield(y), lambda: mapAccumM(func, new_state))) for  #207 (line in Coconut source)
                        [new_state, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #206 (line in Coconut source)

            if not _coconut_match_check_2:  #210 (line in Coconut source)
                if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_2 = True  #210 (line in Coconut source)
                if _coconut_match_check_2:  #210 (line in Coconut source)

                    return _coconut_tail_call_of(_Return)(state)  #210 (line in Coconut source)



            if not _coconut_match_check_2:  #201 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #201 (line in Coconut source)




    return _coconut_tail_call_of(_await_with)(_coconut_where_go_on_1)  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumM)  #193 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #213 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #213 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_S_1], (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut_typevar_B_2])], state: _coconut_typevar_S_1) -> Conduit[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #213 (line in Coconut source)
    """
    scanl :: Monad m => (a -> s -> (s, b)) -> s -> ConduitT a b m ()
    -- mapAccum, without the last state
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(mapAccum(func, state), _Then(const(_done)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #213 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def scanlM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], state: T.Any) -> Conduit[T.Any, T.Any]:  #221 (line in Coconut source)
    """
    scanlM :: Monad m => (a -> s -> m (s, b)) -> s -> ConduitT a b m ()
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(mapAccumM(func, state), _Then(const(_done)))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanlM)  #221 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def scan(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_3], _coconut_typevar_B_3], acc: _coconut_typevar_B_3) -> ConduitT[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_B_3]:  #228 (line in Coconut source)
    """
    scan :: Monad m => (a -> b -> b) -> b -> ConduitT a b m b
    -- yields each state that a fold goes through, except for the first
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(mapAccum)(lambda x, s: ((lambda new: (new, new)))(func(x, s)), acc)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def scanM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #236 (line in Coconut source)
    """
    scanM :: Monad m => (a -> b -> m b) -> b -> ConduitT a b m b
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumM)(lambda x, s: fmap(lambda new: (new, new), func(x, s)), acc)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def chunksOf(size: int) -> Conduit[T.Any, T.List[T.Any]]:  #243 (line in Coconut source)
    """
    chunksOf :: Monad m => Int -> ConduitT a [a] m ()
    -- lists of size inputs, and then one of what's left
    """  #247 (line in Coconut source)
    if size <= 0:  #248 (line in Coconut source)
        raise ValueError(f"chunksOf size must be positive (given {size})")  #249 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(  #250 (line in Coconut source)
        take(size),  #251 (line in Coconut source)
        _Then(lambda xs: _then(_Yield(xs), lambda: chunksOf(size)) if xs else _done))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #243 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _grouping(  #256 (line in Coconut source)
    same: _coconut.typing.Callable[[T.Any, T.Any], bool],  #257 (line in Coconut source)
    first: T.Any,  #258 (line in Coconut source)
    others: T.Any  #259 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, T.Any]:  #260 (line in Coconut source)
    """Yields first and the inputs in a row that are the same as it, for each group."""  #261 (line in Coconut source)
    _coconut_where_group_0 = lambda: (first, list(reversed(_cells(others))))  #263 (line in Coconut source)

    if TYPE_CHECKING:  #265 (line in Coconut source)
        @_coconut_tco  #265 (line in Coconut source)
        def _coconut_where_go_on_2(x: Maybe[T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #265 (line in Coconut source)

            _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
            _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            _coconut_case_item_1 = x  #267 (line in Coconut source)
            if _coconut.bool():  #267 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Just)  #267 (line in Coconut source)
                _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #267 (line in Coconut source)
                if same(first, _coconut_case_x_4):  #267 (line in Coconut source)
                    return _grouping(same, first, (_coconut_case_x_4, others))  #267 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #268 (line in Coconut source)
                _coconut_case_x_5 = _coconut_sentinel  #268 (line in Coconut source)
                return _then(_Yield(_coconut_where_group_0()), lambda: _grouping(same, _coconut_case_x_5, ()))  #268 (line in Coconut source)
            return _Yield(_coconut_where_group_0())  #269 (line in Coconut source)


    else:  #265 (line in Coconut source)
        @_coconut_tco  #265 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": 'ConduitT[T.Any, T.Any, T.Any]'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "ConduitT": lambda: ConduitT})  #265 (line in Coconut source)
        def _coconut_where_go_on_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #265 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
            if not TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_sentinel  #265 (line in Coconut source)
            if not _coconut_match_check_3:  #267 (line in Coconut source)
                if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #267 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #267 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #267 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_15[0]  #267 (line in Coconut source)
                            if not _coconut_match_kwargs:  #267 (line in Coconut source)
                                _coconut_match_check_3 = True  #267 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #267 (line in Coconut source)
                            _coconut_match_check_3 = None  #267 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_16, Just, 'Just', 1, ())  #267 (line in Coconut source)
                if _coconut_match_check_3:  #267 (line in Coconut source)
                    x = _coconut_match_set_name_x  #267 (line in Coconut source)
                    if same(first, x):  #267 (line in Coconut source)

                        return _coconut_tail_call_of(_grouping)(same, first, (x, others))  #267 (line in Coconut source)
                    else:  #267 (line in Coconut source)
                        _coconut_match_check_3 = False  #267 (line in Coconut source)

            if not _coconut_match_check_3:  #268 (line in Coconut source)
                if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #268 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_15 is _coconut_match_temp_17 or _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #268 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #268 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #268 (line in Coconut source)
                            if not _coconut_match_kwargs:  #268 (line in Coconut source)
                                _coconut_match_check_3 = True  #268 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #268 (line in Coconut source)
                            _coconut_match_check_3 = None  #268 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #268 (line in Coconut source)
                if _coconut_match_check_3:  #268 (line in Coconut source)
                    x = _coconut_match_set_name_x  #268 (line in Coconut source)

                    return _coconut_tail_call_of(_then)(_Yield(_coconut_where_group_0()), lambda: _grouping(same, x, ()))  #268 (line in Coconut source)

            if not _coconut_match_check_3:  #269 (line in Coconut source)
                if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_3 = True  #269 (line in Coconut source)
                if _coconut_match_check_3:  #269 (line in Coconut source)

                    return _coconut_tail_call_of(_Yield)(_coconut_where_group_0())  #269 (line in Coconut source)



            if not _coconut_match_check_3:  #265 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #265 (line in Coconut source)




    return _coconut_tail_call_of(_Under)(await_, _Then(_coconut_where_go_on_2))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouping)  #256 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def groupBy(same: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> Conduit[T.Any, T.List[T.Any]]:  #272 (line in Coconut source)
    """
    groupBy :: Monad m => (a -> a -> Bool) -> ConduitT a [a] m ()
    -- lists of the inputs in a row that are the same as the first of them
    """  #276 (line in Coconut source)
    if TYPE_CHECKING:  #277 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([([x,] + xs) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #277 (line in Coconut source)
    else:  #277 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #277 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #277 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #277 (line in Coconut source)
                x = _coconut.unmatched  #277 (line in Coconut source)
                xs = _coconut.unmatched  #277 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #277 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_args[0]  #277 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #277 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #277 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_19[1]  #277 (line in Coconut source)
            if _coconut_match_kwargs:  #277 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)
            x = _coconut_match_set_name_x  #277 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #277 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #277 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #277 (line in Coconut source)
            return [x,] + xs  #277 (line in Coconut source)

    return _coconut_tail_call_of(fuse)(_on_input(lambda x: _grouping(same, x, ())), map(((lambda _coconut_lambda_arg_0: ([([x,] + xs) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #272 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def groupOn1(key: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, (_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #280 (line in Coconut source)
    """
    groupOn1 :: (Monad m, Eq b) => (a -> b) -> ConduitT a (a, [a]) m ()
    -- the first of each group with the same key, and the others
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _grouping(lambda a, b: key(a) == key(b), x, ()))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupOn1)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def groupOn(key: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[T.Any, NonEmpty[T.Any]]:  #288 (line in Coconut source)
    """
    groupOn :: (Monad m, Eq b) => (a -> b) -> ConduitT a (NonEmpty a) m ()
    """  #291 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(NonEmpty(x, xs)) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #292 (line in Coconut source)
    else:  #292 (line in Coconut source)
        @_coconut_tco  #292 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #292 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #292 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut.unmatched  #292 (line in Coconut source)
                x = _coconut.unmatched  #292 (line in Coconut source)
                xs = _coconut.unmatched  #292 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #292 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #292 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_20[1]  #292 (line in Coconut source)
            if _coconut_match_kwargs:  #292 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, xs))', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)
            x = _coconut_match_set_name_x  #292 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #292 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #292 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)
            return _coconut_tail_call_of(NonEmpty)(x, xs)  #292 (line in Coconut source)

    return _coconut_tail_call_of(fuse)(groupOn1(key), map(((lambda _coconut_lambda_arg_0: ([(NonEmpty(x, xs)) for [x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupOn)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def sequence(sink: ConduitT[T.Any, T.Any, T.Any]) -> Conduit[T.Any, T.Any]:  #295 (line in Coconut source)
    """
    sequence :: Monad m => ConduitT i o m o -> ConduitT i o m ()
    -- runs a sink again and again until the input ends, and yields its results
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda x: _then(leftover(x), lambda: _Under(sink, _Then(_Yield))))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence)  #295 (line in Coconut source)


__all__ = [  #303 (line in Coconut source)
    "concatMap",  #304 (line in Coconut source)
    "concat",  #305 (line in Coconut source)
    "concatMapAccum",  #306 (line in Coconut source)
    "concatMapAccumM",  #307 (line in Coconut source)
    "concatMapM",  #308 (line in Coconut source)
    "drop",  #309 (line in Coconut source)
    "enumFromTo",  #310 (line in Coconut source)
    "filter",  #311 (line in Coconut source)
    "foldM",  #312 (line in Coconut source)
    "foldMap",  #313 (line in Coconut source)
    "foldMapM",  #314 (line in Coconut source)
    "head",  #315 (line in Coconut source)
    "iterate",  #316 (line in Coconut source)
    "iterM",  #317 (line in Coconut source)
    "map",  #318 (line in Coconut source)
    "mapM",  #319 (line in Coconut source)
    "mapM_",  #320 (line in Coconut source)
    "peek",  #321 (line in Coconut source)
    "replicate",  #322 (line in Coconut source)
    "replicateM",  #323 (line in Coconut source)
    "sinkList",  #324 (line in Coconut source)
    "sinkNull",  #325 (line in Coconut source)
    "unfold",  #326 (line in Coconut source)
    "unconsM",  #327 (line in Coconut source)
    "unconsEitherM",  #328 (line in Coconut source)
    "sourceList",  #329 (line in Coconut source)
    "sourceNull",  #330 (line in Coconut source)
    "consume",  #331 (line in Coconut source)
    "fold",  #332 (line in Coconut source)
    "mapFoldable",  #333 (line in Coconut source)
    "mapFoldableM",  #334 (line in Coconut source)
    "isolate",  #335 (line in Coconut source)
    "unfoldEither",  #336 (line in Coconut source)
    "unfoldEitherM",  #337 (line in Coconut source)
    "unfoldM",  #338 (line in Coconut source)
    "uncons",  #339 (line in Coconut source)
    "unconsEither",  #340 (line in Coconut source)
    "take",  #341 (line in Coconut source)
    "mapMaybe",  #342 (line in Coconut source)
    "mapMaybeM",  #343 (line in Coconut source)
    "catMaybes",  #344 (line in Coconut source)
    "mapAccum",  #345 (line in Coconut source)
    "mapAccumM",  #346 (line in Coconut source)
    "scanl",  #347 (line in Coconut source)
    "scanlM",  #348 (line in Coconut source)
    "scan",  #349 (line in Coconut source)
    "scanM",  #350 (line in Coconut source)
    "chunksOf",  #351 (line in Coconut source)
    "groupBy",  #352 (line in Coconut source)
    "groupOn1",  #353 (line in Coconut source)
    "groupOn",  #354 (line in Coconut source)
    "sequence"]  #355 (line in Coconut source)
