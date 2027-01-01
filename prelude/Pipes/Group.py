#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb54f9d0d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Pipes/Group.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Group (the pipes-group package): groups of a producer's values, which
can be as long as they like, since they aren't ever in memory as a whole.

    over(groups, takes_$(3), each("aaabccdd"))  # yields a, a, a, b, c, c

    folds((+), 0, ident, view(chunksOf(2), each(range(5))))  # yields 1, 5, 4

They're a FreeT over the producer's monad: a list whose elements are producers,
each of which returns the rest of the list. groups, groupsBy, and chunksOf are
lenses to one (view and over are from Control.Lens); concats and folds turn it
into a producer again.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.classes import seqM  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #19 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #19 (line in Coconut source)
from prelude.Control.Lens.Setter import Setter  #20 (line in Coconut source)
from prelude.Control.Lens.Setter import sets  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import Free  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeF  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import FreeT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import Pure  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import runFreeT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Free import transFreeT  #21 (line in Coconut source)
import prelude.Pipes as _Pipes  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Pipes")  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Pipes import *  # NOQA (re-exported)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Pipes import Producer  #26 (line in Coconut source)
from prelude.Pipes import next  #26 (line in Coconut source)
from prelude.Pipes import yield_  #26 (line in Coconut source)
from prelude.Pipes import _Action  #26 (line in Coconut source)
from prelude.Pipes import _Return  #26 (line in Coconut source)
from prelude.Pipes import _next  #26 (line in Coconut source)
from prelude.Pipes.Parse import _span  #27 (line in Coconut source)
from prelude.Pipes.Parse import _split_at  #27 (line in Coconut source)
from prelude.Pipes.Prelude import foldM_  #28 (line in Coconut source)
from prelude.Pipes.Prelude import fold_  #28 (line in Coconut source)


#: FreeT (Producer a m) m x
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    Groups = _coconut.TypeAliasType("Groups", 'FreeT[T.Any, T.Any, _coconut_typevar_X_0]', type_params=(_coconut_typevar_A_0, _coconut_typevar_X_0,))  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Groups = _coconut_type_alias('Groups', 'FreeT[T.Any, T.Any, _coconut_typevar_X_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_X_0,))  #32 (line in Coconut source)



# Putting groups together:


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def concats(groups: Groups[T.Any, _coconut_typevar_X_1]) -> Producer[T.Any, _coconut_typevar_X_1]:  #38 (line in Coconut source)
    """
    concats :: Monad m => FreeT (Producer a m) m x -> Producer a m x
    -- all of the groups, one after the other
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(_with_each)(ident, concats, groups)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concats)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _with_each(  #46 (line in Coconut source)
    change: _coconut.typing.Callable[[Producer[T.Any, T.Any]], Producer[T.Any, T.Any]],  #47 (line in Coconut source)
    go_on: _coconut.typing.Callable[[FreeT], Producer[T.Any, T.Any]],  #48 (line in Coconut source)
    groups: FreeT  #49 (line in Coconut source)
    ) -> Producer[T.Any, T.Any]:  #50 (line in Coconut source)
    """The first group, changed, and then what go_on makes of the others."""  #51 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(runFreeT(groups)), (lambda found:  #52 (line in Coconut source)
        ((bind)(change(found.fx), go_on) if (isinstance)(found, Free) else _Return(found.x))))  #53 (line in Coconut source)


# Lenses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_each)  #46 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def grouping(  #60 (line in Coconut source)
    split: _coconut.typing.Callable[[T.Any], T.Any],  #61 (line in Coconut source)
    join: _coconut.typing.Callable[[FreeT], Producer[T.Any, T.Any]]  #62 (line in Coconut source)
    ) -> Lens:  #63 (line in Coconut source)
    """
    grouping -- (not in Haskell: the lens of a function that splits a producer
    --  into groups, and one that puts them together again)
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(lens)(split, lambda _, groups: join(groups))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grouping)  #60 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _groups(  #71 (line in Coconut source)
    first: _coconut.typing.Callable[[T.Any, Producer[T.Any, T.Any]], Producer[T.Any, Producer[T.Any, T.Any]]],  #72 (line in Coconut source)
    p: Producer[T.Any, T.Any]  #73 (line in Coconut source)
    ) -> FreeT:  #74 (line in Coconut source)
    """
    The groups of p, where first(x, rest) is the one that starts with x, and
    returns what comes after it.
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(FreeT)(fmap(_coconut_partial(_group, first), next(p)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #71 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _group(first: _coconut.typing.Callable[[T.Any, Producer[T.Any, T.Any]], Producer[T.Any, Producer[T.Any, T.Any]]], found: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> FreeF:  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #82 (line in Coconut source)
                pass  #82 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #82 (line in Coconut source)
                _coconut.match_unhandled(found)  #82 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #82 (line in Coconut source)
                    pass  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(found)  #82 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #89 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(found))[0]  #89 (line in Coconut source)
            return Pure(r)  #89 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #90 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #90 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #90 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
            rest = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
            return Free(first(x, rest).__fmap__(_coconut_partial(_groups, first)))  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('2 first, found', {"first": '_coconut.typing.Callable[[T.Any, Producer[T.Any, T.Any]], Producer[T.Any, Producer[T.Any, T.Any]]]', "found": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": 'FreeF'})  #82 (line in Coconut source)
    def _group(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #89 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_1[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #89 (line in Coconut source)
                        _coconut_match_check_0 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                r = _coconut_match_set_name_r  #89 (line in Coconut source)

                return _coconut_tail_call_of(Pure)(r)  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("first" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #90 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #90 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #90 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #90 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #90 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_0 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #90 (line in Coconut source)
                        _coconut_match_check_0 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                first = _coconut_match_set_name_first  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #90 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #90 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(first, Right((x, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)

                return _coconut_tail_call_of(Free)(first(x, rest).__fmap__(_coconut_partial(_groups, first)))  #90 (line in Coconut source)



        if not _coconut_match_check_0:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _group', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #82 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def groupsBy(equals: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Lens:  #93 (line in Coconut source)
    """
    groupsBy :: Monad m => (a -> a -> Bool) -> Lens' (Producer a m x) (FreeT (Producer a m) m x)
    -- each group is of those that are equal to its first
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(grouping)(_coconut_lambda_partial(  #98 (line in Coconut source)
        _groups, lambda x, rest: (bind)(yield_(x), (lambda _: _span(_coconut_partial(equals, x), rest)))), concats)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupsBy)  #93 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _while_next_to(  #103 (line in Coconut source)
    equals: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #104 (line in Coconut source)
    x: T.Any,  #105 (line in Coconut source)
    rest: Producer[T.Any, T.Any]  #106 (line in Coconut source)
    ) -> Producer[T.Any, Producer[T.Any, T.Any]]:  #107 (line in Coconut source)
    """x, and what's after it, for as long as each is equal to the one before it."""  #108 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(yield_(x), (lambda _: _next(rest))), (lambda found: (  #109 (line in Coconut source)
        _Return(_Return(found.x)) if (isinstance)(found, Left)  #110 (line in Coconut source)
        else _while_next_to(equals, *found.x) if equals(x, found.x[0])  #111 (line in Coconut source)
        else _Return((seqM)(yield_(found.x[0]), found.x[1])))))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_while_next_to)  #103 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def groupsBy_(equals: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Lens:  #116 (line in Coconut source)
    """
    groupsBy' :: Monad m => (a -> a -> Bool) -> Lens' (Producer a m x) (FreeT (Producer a m) m x)
    -- in each group, each is equal to the one before it
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(grouping)(_coconut_partial(_groups, _coconut_partial(_while_next_to, equals)), concats)  #121 (line in Coconut source)


#: groups :: (Monad m, Eq a) => Lens' (Producer a m x) (FreeT (Producer a m) m x)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupsBy_)  #116 (line in Coconut source)


groups: Lens = groupsBy((_coconut.operator.eq))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def chunksOf(n: int) -> Lens:  #128 (line in Coconut source)
    """
    chunksOf :: Monad m => Int -> Lens' (Producer a m x) (FreeT (Producer a m) m x)
    -- groups of n values, and what's left
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(grouping)(_coconut_lambda_partial(_groups, lambda x, rest: _split_at(n, (seqM)(yield_(x), rest))), concats)  #133 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #128 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def intercalates(  #139 (line in Coconut source)
    sep: Producer[_coconut_typevar_A_1, T.Any],  #140 (line in Coconut source)
    groups: Groups[_coconut_typevar_A_1, _coconut_typevar_X_2]  #141 (line in Coconut source)
    ) -> Producer[_coconut_typevar_A_1, _coconut_typevar_X_2]:  #142 (line in Coconut source)
    """
    intercalates :: Monad m => Producer a m () -> FreeT (Producer a m) m x -> Producer a m x
    -- concats, with sep between two groups
    """  #146 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _coconut_where_others_0(rest: FreeT) -> Producer[T.Any, T.Any]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(_with_each)(lambda group: (bind)(sep, (lambda _: group)), _coconut_where_others_0, rest)  #149 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_others_0, None, lambda: {"FreeT": lambda: FreeT, "Producer": lambda: Producer, "T": lambda: T})  #148 (line in Coconut source)


    return _coconut_tail_call_of(_with_each)(ident, _coconut_where_others_0, groups)  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalates)  #139 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _step(  #152 (line in Coconut source)
    groups: FreeT,  #153 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #154 (line in Coconut source)
    ) -> FreeT:  #155 (line in Coconut source)
    """groups, where func makes an action of a FreeF from the first one."""  #156 (line in Coconut source)
    return _coconut_tail_call_of(FreeT)((bind)(runFreeT(groups),  #157 (line in Coconut source)
        (lambda found: func(found.fx) if (isinstance)(found, Free) else pure(found))))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #152 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def takes(n: int, m: FreeT) -> FreeT:  #162 (line in Coconut source)
    """
    takes :: (Functor f, Monad m) => Int -> FreeT f m () -> FreeT f m ()
    -- the first n groups. What comes after them isn't even run
    """  #166 (line in Coconut source)
    if n <= 0:  #167 (line in Coconut source)
        return _coconut_tail_call_of(FreeT.__pure__)(())  #167 (line in Coconut source)
    return _coconut_tail_call_of(_step)(  #167 (line in Coconut source)
        m, lambda fx: pure(Free(fmap(_coconut_partial(takes, n - 1), fx))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takes)  #162 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def takes_(n: int, groups: Groups[_coconut_typevar_A_2, _coconut_typevar_X_3]) -> Groups[_coconut_typevar_A_2, _coconut_typevar_X_3]:  #172 (line in Coconut source)
    """
    takes' :: Monad m => Int -> FreeT (Producer a m) m x -> FreeT (Producer a m) m x
    -- the first n groups. Those after them are run, to get to the result
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_step)(groups, lambda group: (  #177 (line in Coconut source)
        pure(Free(group.__fmap__(_coconut_partial(takes_, n - 1)))) if n > 0  #178 (line in Coconut source)
        else (bind)(_drained(group), (lambda rest: runFreeT(takes_(0, rest))))))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takes_)  #172 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _drained(group: Producer[T.Any, T.Any]) -> T.Any:  #183 (line in Coconut source)
    """What the group returns, without its values."""  #184 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), fold_(lambda acc, _: acc, (), ident, group))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drained)  #183 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def drops(n: int, groups: Groups[_coconut_typevar_A_3, _coconut_typevar_X_4]) -> Groups[_coconut_typevar_A_3, _coconut_typevar_X_4]:  #188 (line in Coconut source)
    """
    drops :: Monad m => Int -> FreeT (Producer a m) m x -> FreeT (Producer a m) m x
    -- without the first n groups
    """  #192 (line in Coconut source)
    if n <= 0:  #193 (line in Coconut source)
        return groups  #193 (line in Coconut source)
    return _coconut_tail_call_of(_step)(groups,  #193 (line in Coconut source)
        lambda group: (bind)(_drained(group), (lambda rest: runFreeT(drops(n - 1, rest)))))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drops)  #188 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def maps(func: _coconut.typing.Callable[[T.Any], T.Any], groups: FreeT) -> FreeT:  #198 (line in Coconut source)
    """
    maps :: (Monad m, Functor g) => (forall r . f r -> g r) -> FreeT f m x -> FreeT g m x
    -- what func makes of each group, which has to return the same
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(transFreeT)(func, groups)  #203 (line in Coconut source)


#: individually :: (Monad m, Functor g) => Setter (FreeT f m x) (FreeT g m x) (f (FreeT f m x)) (g (FreeT f m x))
#: -- each of the groups: over(individually, func, groups) is maps(func, groups)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maps)  #198 (line in Coconut source)


individually: Setter = sets(maps)  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)


# Folds:


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def folds(  #214 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_4], _coconut_typevar_S_0],  #215 (line in Coconut source)
    begin: _coconut_typevar_S_0,  #216 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_B_0],  #217 (line in Coconut source)
    groups: Groups[_coconut_typevar_A_4, _coconut_typevar_X_5]  #218 (line in Coconut source)
    ) -> Producer[_coconut_typevar_B_0, _coconut_typevar_X_5]:  #219 (line in Coconut source)
    """
    folds :: Monad m => (x -> a -> x) -> x -> (x -> b) -> FreeT (Producer a m) m r -> Producer b m r
    -- a fold of each group
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_folds)(_coconut_partial(fold_, func, begin, done), groups)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(folds)  #214 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def foldsM(  #227 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #228 (line in Coconut source)
    begin: T.Any,  #229 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #230 (line in Coconut source)
    groups: Groups[T.Any, _coconut_typevar_X_6]  #231 (line in Coconut source)
    ) -> Producer[T.Any, _coconut_typevar_X_6]:  #232 (line in Coconut source)
    """
    foldsM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> FreeT (Producer a m) m r -> Producer b m r
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_folds)(_coconut_partial(foldM_, func, begin, done), groups)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldsM)  #227 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _folds(fold: _coconut.typing.Callable[[T.Any], T.Any], groups: FreeT) -> Producer[T.Any, T.Any]:  #239 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            group = _coconut.typing.cast(_coconut.typing.Any, None)  #241 (line in Coconut source)
        else:  #240 (line in Coconut source)
            try: group = _coconut_lambda_locals_0['group'] if 'group' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #240 (line in Coconut source)
            except _coconut.NameError: pass  #240 (line in Coconut source)
        @_coconut_tco  #240 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #240 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #240 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #240 (line in Coconut source)
                x = _coconut.unmatched  #240 (line in Coconut source)
                rest = _coconut.unmatched  #240 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #240 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #240 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #240 (line in Coconut source)
            if _coconut_match_kwargs:  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)
            x = _coconut_match_set_name_x  #240 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #240 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #240 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #240 (line in Coconut source)
            return _coconut_tail_call_of(yield_(x).__fmap__)(const(rest))  #242 (line in Coconut source)

        return _coconut_lambda_0  #240 (line in Coconut source)
    return _coconut_tail_call_of(_with_each)(  #240 (line in Coconut source)
        lambda group: (bind)(_Action(fold(group)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: group, ))))),  #241 (line in Coconut source)
        _coconut_partial(_folds, fold),  #244 (line in Coconut source)
        groups)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folds)  #239 (line in Coconut source)


__all__ = [  #249 (line in Coconut source)
    *_Pipes.__all__,  #250 (line in Coconut source)
    "Groups",  #251 (line in Coconut source)
    "groups",  #252 (line in Coconut source)
    "groupsBy",  #253 (line in Coconut source)
    "groupsBy_",  #254 (line in Coconut source)
    "grouping",  #255 (line in Coconut source)
    "chunksOf",  #256 (line in Coconut source)
    "takes",  #257 (line in Coconut source)
    "takes_",  #258 (line in Coconut source)
    "drops",  #259 (line in Coconut source)
    "maps",  #260 (line in Coconut source)
    "individually",  #261 (line in Coconut source)
    "concats",  #262 (line in Coconut source)
    "intercalates",  #263 (line in Coconut source)
    "folds",  #264 (line in Coconut source)
    "foldsM",  #265 (line in Coconut source)
    "Free",  #266 (line in Coconut source)
    "FreeF",  #267 (line in Coconut source)
    "FreeT",  #268 (line in Coconut source)
    "Pure",  #269 (line in Coconut source)
    "runFreeT",  #270 (line in Coconut source)
    "transFreeT"]  #271 (line in Coconut source)
