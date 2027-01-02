#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94e17143

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Pipes/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Parse (the pipes-parse package): reading only a part of a producer, and
putting back what wasn't needed.

    @do
    async def two_sums() -> Parser[int, (int; int)]:
        first = await zoom(splitAt(3), foldAll((+), 0, ident))
        rest = await foldAll((+), 0, ident)
        return pure((first, rest))

    evalStateT(two_sums(), each(range(10)))  # (3, 42), in the producer's monad

A parser is a StateT whose state is the producer, without what's been read:
draw takes the next value, unDraw puts one back, and runStateT also gives
what's left. span, splitAt, and groupBy are lenses to the beginning of a
producer, for zoom (from Control.Lens) and view. What they give is a producer
that returns the rest.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import seqM  #22 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import lift  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #24 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #24 (line in Coconut source)
from prelude.Control.Lens.Zoom import zoom  #25 (line in Coconut source)
from prelude.Control.Monad import forever  #26 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #28 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Pipes")  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Pipes import *  # NOQA (re-exported)  #31 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #31 (line in Coconut source)
import prelude.Pipes as _Pipes  #32 (line in Coconut source)
from prelude.Pipes import Consumer  #33 (line in Coconut source)
from prelude.Pipes import Pipe  #33 (line in Coconut source)
from prelude.Pipes import Producer  #33 (line in Coconut source)
from prelude.Pipes import await_  #33 (line in Coconut source)
from prelude.Pipes import connect  #33 (line in Coconut source)
from prelude.Pipes import feed  #33 (line in Coconut source)
from prelude.Pipes import next  #33 (line in Coconut source)
from prelude.Pipes import runEffect  #33 (line in Coconut source)
from prelude.Pipes import yield_  #33 (line in Coconut source)
from prelude.Pipes import _Action  #33 (line in Coconut source)
from prelude.Pipes import _Return  #33 (line in Coconut source)
from prelude.Pipes import _next  #33 (line in Coconut source)
from prelude.Pipes.Prelude import foldM_  #47 (line in Coconut source)
from prelude.Pipes.Prelude import fold_  #47 (line in Coconut source)
from prelude.Pipes.Prelude import _cons  #47 (line in Coconut source)
from prelude.Pipes.Prelude import _reversed  #47 (line in Coconut source)


#: type Parser a m r = forall x . StateT (Producer a m x) m r
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    Parser = _coconut.TypeAliasType("Parser", 'StateT[Producer[_coconut_typevar_A_0, T.Any], T.Any, _coconut_typevar_R_0]', type_params=(_coconut_typevar_A_0, _coconut_typevar_R_0,))  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    Parser = _coconut_type_alias('Parser', 'StateT[Producer[_coconut_typevar_A_0, T.Any], T.Any, _coconut_typevar_R_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_R_0,))  #51 (line in Coconut source)



# Parsing:


if TYPE_CHECKING:  #57 (line in Coconut source)
    def _drawn(found: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> (_coconut.typing.Tuple[Maybe[T.Any], T.Any]):  #57 (line in Coconut source)
        """What was drawn, and the rest."""  #57 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #57 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #57 (line in Coconut source)
                pass  #57 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #57 (line in Coconut source)
                _coconut.match_unhandled(found)  #57 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #57 (line in Coconut source)
                    pass  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #57 (line in Coconut source)
            else:  #57 (line in Coconut source)
                _coconut.match_must_be_total(found)  #57 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut.isinstance(found, Left):  #60 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Left)(found))[0]  #60 (line in Coconut source)
            return (nothing, _Return(r))  #60 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #61 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #61 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #61 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #61 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
            rest = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
            return (Just(x), rest)  #61 (line in Coconut source)


        #: draw :: Monad m => Parser a m (Maybe a)
        #: -- the next value, or Nothing at the end
        raise _coconut.NotImplementedError  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": '(_coconut.typing.Tuple[Maybe[T.Any], T.Any])'})  #57 (line in Coconut source)
    def _drawn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """What was drawn, and the rest."""  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #60 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_1[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #60 (line in Coconut source)
                        _coconut_match_check_0 = None  #60 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                r = _coconut_match_set_name_r  #60 (line in Coconut source)

                return (nothing, _Return(r))  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #61 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #61 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #61 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #61 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #61 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #61 (line in Coconut source)
                        _coconut_match_check_0 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #61 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #61 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((x, rest)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)

                return (Just(x), rest)  #61 (line in Coconut source)





        if not _coconut_match_check_0:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #57 (line in Coconut source)




draw: Parser[T.Any, Maybe[T.Any]] = StateT(_coconut_base_compose(next, (_coconut_partial(fmap, _drawn), 0, False)))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

#: skip :: Monad m => Parser a m Bool
#: -- leaves out the next value, if there is one
skip: Parser[T.Any, bool] = draw.__fmap__((_coconut_complex_partial(isinstance, {1: Just}, 2, ())))  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def foldAll(  #73 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_1], _coconut_typevar_X_0],  #74 (line in Coconut source)
    begin: _coconut_typevar_X_0,  #75 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_B_0]  #76 (line in Coconut source)
    ) -> Parser[_coconut_typevar_A_1, _coconut_typevar_B_0]:  #77 (line in Coconut source)
    """
    foldAll :: Monad m => (x -> a -> x) -> x -> (x -> b) -> Parser a m b
    -- of everything that's left
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda p: fmap(_at_end, fold_(func, begin, done, p)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldAll)  #73 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def foldAllM(  #85 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #86 (line in Coconut source)
    begin: T.Any,  #87 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any]  #88 (line in Coconut source)
    ) -> Parser[T.Any, T.Any]:  #89 (line in Coconut source)
    """
    foldAllM :: Monad m => (x -> a -> m x) -> m x -> (x -> m b) -> Parser a m b
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda p: fmap(_at_end, foldM_(func, begin, done, p)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldAllM)  #85 (line in Coconut source)


def _at_end(found: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #96 (line in Coconut source)
    return (found[0], _Return(found[1]))  #96 (line in Coconut source)


#: drawAll :: Monad m => Parser a m [a]
#: -- everything that's left, which all has to fit in memory
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #96 (line in Coconut source)


drawAll: Parser[T.Any, _coconut.typing.Sequence[T.Any]] = foldAll(_cons, None, _reversed)  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

#: skipAll :: Monad m => Parser a m ()
skipAll: Parser[T.Any, Unit] = foldAll(lambda acc, _: acc, (), ident)  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def unDraw(x: _coconut_typevar_A_2) -> Parser[_coconut_typevar_A_2, Unit]:  #107 (line in Coconut source)
    """
    unDraw :: Monad m => a -> Parser a m ()
    -- puts a value back, to be drawn next
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda rest: (seqM)(yield_(x), rest))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unDraw)  #107 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _put_back(found: Maybe[T.Any]) -> Parser[T.Any, Maybe[T.Any]]:  #115 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #117 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #117 (line in Coconut source)
            return unDraw(x).__fmap__(const(Just(x)))  #117 (line in Coconut source)
        return StateT.__pure__(nothing)  #118 (line in Coconut source)


#: peek :: Monad m => Parser a m (Maybe a)
#: -- the next value, which can still be drawn
else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Maybe[T.Any]', "return": 'Parser[T.Any, Maybe[T.Any]]'})  #115 (line in Coconut source)
    def _put_back(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #117 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #117 (line in Coconut source)
                        _coconut_match_check_1 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)

                return _coconut_tail_call_of(unDraw(x).__fmap__)(const(Just(x)))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)

                return _coconut_tail_call_of(StateT.__pure__)(nothing)  #118 (line in Coconut source)





        if not _coconut_match_check_1:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_back', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #115 (line in Coconut source)




peek: Parser[T.Any, Maybe[T.Any]] = draw.__bind__(_put_back)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)

#: isEndOfInput :: Monad m => Parser a m Bool
isEndOfInput: Parser[T.Any, bool] = peek.__fmap__((_coconut_complex_partial(_coconut.operator.eq, {1: nothing}, 2, ())))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


# Lenses:


@_coconut_tco  #132 (line in Coconut source)
def splitting(split: _coconut.typing.Callable[[Producer[T.Any, T.Any]], Producer[T.Any, T.Any]]) -> Lens:  #132 (line in Coconut source)
    """
    splitting -- (not in Haskell: the lens of a function that gives the
    --  beginning of a producer, as a producer that returns the rest)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(lens)(split, lambda _, p: (bind)(p, ident))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitting)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _each_next(  #140 (line in Coconut source)
    p: Producer[T.Any, T.Any],  #141 (line in Coconut source)
    go_on: _coconut.typing.Callable[[T.Any, Producer[T.Any, T.Any]], Producer[T.Any, T.Any]]  #142 (line in Coconut source)
    ) -> Producer[T.Any, T.Any]:  #143 (line in Coconut source)
    """Goes on with the next value and the rest, or is done, with nothing left."""  #144 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next(p), (lambda found: (  #145 (line in Coconut source)
        go_on(*found.x) if (isinstance)(found, Right) else _Return(_Return(found.x)))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_next)  #140 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _span(pred: _coconut.typing.Callable[[T.Any], T.Any], p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(_each_next)(p, lambda x, rest:  #151 (line in Coconut source)
        ((bind)(yield_(x), (lambda _: _span(pred, rest))) if pred(x)  #152 (line in Coconut source)
        else _Return((seqM)(yield_(x), rest))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> Lens:  #157 (line in Coconut source)
    """
    span :: Monad m => (a -> Bool) -> Lens' (Producer a m x) (Producer a m (Producer a m x))
    -- the values until there's one that pred isn't true of
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(_coconut_partial(_span, pred))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _split_at(n: int, p: Producer[T.Any, T.Any]) -> Producer[T.Any, T.Any]:  #165 (line in Coconut source)
    if n <= 0:  #166 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(p)  #166 (line in Coconut source)
    return _coconut_tail_call_of(_each_next)(p, lambda x, rest: (bind)(yield_(x), (lambda _: _split_at(n - 1, rest))))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_at)  #165 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def splitAt(n: int) -> Lens:  #171 (line in Coconut source)
    """
    splitAt :: Monad m => Int -> Lens' (Producer a m x) (Producer a m (Producer a m x))
    -- the first n values
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(_coconut_partial(_split_at, n))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def groupBy(equals: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Lens:  #179 (line in Coconut source)
    """
    groupBy :: Monad m => (a -> a -> Bool) -> Lens' (Producer a m x) (Producer a m (Producer a m x))
    -- the first value, and those after it that are equal to it
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(splitting)(lambda p: _each_next(  #184 (line in Coconut source)
        p, lambda x, rest: _span(_coconut_partial(equals, x), (seqM)(yield_(x), rest))))  #185 (line in Coconut source)


#: group :: (Monad m, Eq a) => Lens' (Producer a m x) (Producer a m (Producer a m x))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #179 (line in Coconut source)


group: Lens = groupBy((_coconut.operator.eq))  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


# To and from pipes:


@_coconut_tco  #196 (line in Coconut source)
def toParser(consumer: Consumer[Maybe[T.Any], T.Any]) -> Parser[T.Any, T.Any]:  #196 (line in Coconut source)
    """
    toParser :: Monad m => Consumer (Maybe a) m r -> Parser a m r
    -- a consumer that gets Nothing at the end
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(feed(_Action(draw), hoist(lift, consumer)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toParser)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def toParser_(consumer: Consumer[T.Any, T.Never]) -> Parser[T.Any, Unit]:  #204 (line in Coconut source)
    """
    toParser_ :: Monad m => Consumer a m X -> Parser a m ()
    -- a consumer that takes everything
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda p: fmap(lambda r: ((), _Return(r)), runEffect(connect(p, consumer))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toParser_)  #204 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #212 (line in Coconut source)

def parsed(  #212 (line in Coconut source)
    parser: Parser[_coconut_typevar_A_3, Either[T.Any, _coconut_typevar_B_1]],  #213 (line in Coconut source)
    p: Producer[_coconut_typevar_A_3, T.Any]) -> Producer[_coconut_typevar_B_1, (_coconut.typing.Tuple[T.Any, Producer[_coconut_typevar_A_3, T.Any]])]:  #214 (line in Coconut source)
    """
    parsed :: Monad m => Parser a m (Either e b) -> Producer a m r -> Producer b m (e, Producer a m r)
    -- what parser makes, over and over, until it's a Left; that and what's
    --  left are the result
    """  #220 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((bind)(yield_(found.x), (lambda _: parsed(parser, rest))) if  #222 (line in Coconut source)
            (isinstance)(found, Right) else _Return((found.x, rest)))) for  #223 (line in Coconut source)
            [found, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #221 (line in Coconut source)
    else:  #221 (line in Coconut source)
        @_coconut_tco  #221 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #221 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #221 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #221 (line in Coconut source)
                found = _coconut.unmatched  #221 (line in Coconut source)
                rest = _coconut.unmatched  #221 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #221 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, rest))', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #221 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #221 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, rest))', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_7[0]  #221 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_7[1]  #221 (line in Coconut source)
            if _coconut_match_kwargs:  #221 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, rest))', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)
            found = _coconut_match_set_name_found  #221 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #221 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #221 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((found, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)
            if (isinstance)(found, Right):  #223 (line in Coconut source)
                return _coconut_tail_call_of((bind))(yield_(found.x), (lambda _: parsed(parser, rest)))  #222 (line in Coconut source)
            return _coconut_tail_call_of(_Return)((found.x, rest))  #223 (line in Coconut source)

    return T.cast(T.Any, _Action(runStateT(parser, p))).__bind__(  #221 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(((bind)(yield_(found.x), (lambda _: parsed(parser, rest))) if  #222 (line in Coconut source)
        (isinstance)(found, Right) else _Return((found.x, rest)))) for  #223 (line in Coconut source)
        [found, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #212 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _as_either(found: Maybe[T.Any]) -> Either[Unit, T.Any]:  #227 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #227 (line in Coconut source)
        Left(()), Right, found)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_either)  #227 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #232 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def parsed_(  #232 (line in Coconut source)
    parser: Parser[_coconut_typevar_A_4, Maybe[_coconut_typevar_B_2]],  #233 (line in Coconut source)
    p: Producer[_coconut_typevar_A_4, T.Any]) -> Producer[_coconut_typevar_B_2, Producer[_coconut_typevar_A_4, T.Any]]:  #234 (line in Coconut source)
    """
    parsed_ :: Monad m => Parser a m (Maybe b) -> Producer a m r -> Producer b m (Producer a m r)
    -- until it's Nothing
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(parsed(parser.__fmap__(_as_either), p).__fmap__)(_coconut.operator.itemgetter((1)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed_)  #232 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def parseForever(parser: Parser[_coconut_typevar_A_5, Either[T.Any, _coconut_typevar_B_3]]) -> Pipe[_coconut_typevar_A_5, _coconut_typevar_B_3, T.Any]:  #243 (line in Coconut source)
    """
    parseForever :: Monad m => (forall n. Monad n => Parser a n (Either r b)) -> Pipe a b m r
    -- what parser makes of what the pipe awaits, until it's a Left
    """  #247 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def _coconut_where_go_0(p: Producer[T.Any, T.Any]) -> Pipe[T.Any, T.Any, T.Any]:  #249 (line in Coconut source)
        @_coconut_tco  #250 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #250 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #250 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #250 (line in Coconut source)
                found = _coconut.unmatched  #250 (line in Coconut source)
                rest = _coconut.unmatched  #250 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #250 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, rest))', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #250 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #250 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, rest))', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_8[0]  #250 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_8[1]  #250 (line in Coconut source)
            if _coconut_match_kwargs:  #250 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((found, rest))', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)
            found = _coconut_match_set_name_found  #250 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #250 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #250 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((found, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #250 (line in Coconut source)
            if (isinstance)(found, Right):  #252 (line in Coconut source)
                return _coconut_tail_call_of((bind))(yield_(found.x), (lambda _: _coconut_where_go_0(rest)))  #251 (line in Coconut source)
            return _coconut_tail_call_of(_Return)(found.x)  #252 (line in Coconut source)

        return _coconut_tail_call_of((bind))(runStateT(parser, p), (_coconut_lambda_1))  #250 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"Producer": lambda: Producer, "T": lambda: T, "Pipe": lambda: Pipe})  #249 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(forever((bind)(_Action(await_), yield_)))  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseForever)  #243 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #256 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def parseForever_(parser: Parser[_coconut_typevar_A_6, Maybe[_coconut_typevar_B_4]]) -> Pipe[_coconut_typevar_A_6, _coconut_typevar_B_4, Unit]:  #256 (line in Coconut source)
    """
    parseForever_ :: Monad m => (forall n. Monad n => Parser a n (Maybe b)) -> Pipe a b m ()
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(parseForever)(parser.__fmap__(_as_either))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseForever_)  #256 (line in Coconut source)


__all__ = [  #263 (line in Coconut source)
    "Parser",  #264 (line in Coconut source)
    "draw",  #265 (line in Coconut source)
    "skip",  #266 (line in Coconut source)
    "drawAll",  #267 (line in Coconut source)
    "skipAll",  #268 (line in Coconut source)
    "unDraw",  #269 (line in Coconut source)
    "peek",  #270 (line in Coconut source)
    "isEndOfInput",  #271 (line in Coconut source)
    "foldAll",  #272 (line in Coconut source)
    "foldAllM",  #273 (line in Coconut source)
    "splitting",  #274 (line in Coconut source)
    "span",  #275 (line in Coconut source)
    "splitAt",  #276 (line in Coconut source)
    "groupBy",  #277 (line in Coconut source)
    "group",  #278 (line in Coconut source)
    "toParser",  #279 (line in Coconut source)
    "toParser_",  #280 (line in Coconut source)
    "parsed",  #281 (line in Coconut source)
    "parsed_",  #282 (line in Coconut source)
    "parseForever",  #283 (line in Coconut source)
    "parseForever_",  #284 (line in Coconut source)
    "zoom",  #285 (line in Coconut source)
    "StateT",  #286 (line in Coconut source)
    "runStateT",  #287 (line in Coconut source)
    "evalStateT",  #288 (line in Coconut source)
    "execStateT"]  #289 (line in Coconut source)
__all__.extend(_Pipes.__all__)  # NOQA (re-exported; pyright reads this form)  #291 (line in Coconut source)
