#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x366812f

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Control/Scanl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Scanl (the foldl package): scans as values. A Scan turns each element
into a result with the help of a state, so it's a fold that gives as many
results as there were elements; they combine in the same ways as folds do.

    import prelude.Control.Scanl as SL
    running = SL.postscan(L.sum / L.length)      # a running average
    SL.scan(running, [1, 2, 6]) == [1, 1.5, 3]

Scans also compose: scan2 .. scan1 (and Control.Arrow's functions) gives each
of scan1's results to scan2. A ScanM is a Scan whose steps are actions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.arithmetic import LiftedNum  #16 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import liftA2  #17 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.foldable import traverse  #18 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #18 (line in Coconut source)
from prelude.base.foldable import mapAccumR  #18 (line in Coconut source)
from prelude.Control.Foldl import Fold  #19 (line in Coconut source)
from prelude.Control.Foldl import _identity  #19 (line in Coconut source)
from prelude.Control.Monad.State import State  #20 (line in Coconut source)
from prelude.Control.Monad.State import state  #20 (line in Coconut source)
from prelude.Control.Monad.State import runState  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #21 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    def _combined(fx: (_coconut.typing.Tuple[T.Any, T.Any]), ay: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]):  #24 (line in Coconut source)
        """(f, x) and (a, y) into (f(a), (x, y)), for scans that run side by side."""  #24 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
            if _coconut.isinstance(fx, _coconut.tuple) and _coconut.len(fx) == 2:  #24 (line in Coconut source)
                if _coconut.isinstance(ay, _coconut.tuple) and _coconut.len(ay) == 2:  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(ay, ay if not _coconut.isinstance(ay, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(fx, fx if not _coconut.isinstance(fx, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #24 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((fx,)))  #27 (line in Coconut source)
        _coconut_case_item_0 = fx  #27 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ay,)))  #27 (line in Coconut source)
        _coconut_case_item_1 = ay  #27 (line in Coconut source)
        if _coconut.bool():  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #27 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #27 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #27 (line in Coconut source)
            f = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            x = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            a = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            y = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            return (f(a), (x, y))  #27 (line in Coconut source)


        raise _coconut.NotImplementedError  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    @_coconut_match_params('2 fx, ay', {"fx": '(_coconut.typing.Tuple[T.Any, T.Any])', "ay": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])])'})  #24 (line in Coconut source)
    def _combined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """(f, x) and (a, y) into (f(a), (x, y)), for scans that run side by side."""  #24 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
        if not _coconut_match_check_0:  #27 (line in Coconut source)
            if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #27 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #27 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_0[0]  #27 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #27 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #27 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #27 (line in Coconut source)
                    if not _coconut_match_kwargs:  #27 (line in Coconut source)
                        _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                f = _coconut_match_set_name_f  #27 (line in Coconut source)
                x = _coconut_match_set_name_x  #27 (line in Coconut source)
                a = _coconut_match_set_name_a  #27 (line in Coconut source)
                y = _coconut_match_set_name_y  #27 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #27 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((f, x), (a, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)

                return (f(a), (x, y))  #27 (line in Coconut source)



        if _coconut_match_check_0 is False:  #24 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _combined', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Scan(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __match_args__ = ('step', 'begin')  #30 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]', begin: 'T.Any'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def begin(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Scan(_coconut.NamedTuple("Scan", [("step", '_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]'), ("begin", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Scan(_coconut_data_fields_Scan[_coconut_typevar_A_0, _coconut_typevar_B_0], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
    """
    data Scan a b = forall x. Scan (a -> State x b) x
    -- what to do with each element, and the initial state
    """  #34 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('step', 'begin')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        step: _coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]  #30 (line in Coconut source)
        begin: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)

    def __fmap__(  #36 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Scan[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #37 (line in Coconut source)
        return Scan(  #36 (line in Coconut source)
            _coconut_base_compose(self.step, (_coconut_partial(fmap, func), 0, False)), self.begin)  #37 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __pure__(x: T.Any) -> Scan[T.Any, T.Any]:  #41 (line in Coconut source)
        return Scan(lambda _: State.__pure__(x), ())  #41 (line in Coconut source)


    def __ap__(self, other: Scan[_coconut_typevar_A_0, T.Any]) -> Scan[_coconut_typevar_A_0, T.Any]:  #43 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #43 (line in Coconut source)
            else:  #43 (line in Coconut source)
                try: a = _coconut_lambda_locals_0['a'] if 'a' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #43 (line in Coconut source)
                except _coconut.NameError: pass  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_combined(  #45 (line in Coconut source)
                            runState(self.step(a), x), runState(other.step(a), y))) for  #46 (line in Coconut source)
                        [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #45 (line in Coconut source)
            else:  #43 (line in Coconut source)
                @_coconut_tco  #43 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #43 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
                    if TYPE_CHECKING:  #43 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #43 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #43 (line in Coconut source)
                        x = _coconut_sentinel  #43 (line in Coconut source)
                        y = _coconut_sentinel  #43 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #43 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #43 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #43 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #43 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_2[1]  #43 (line in Coconut source)
                    if _coconut_match_kwargs:  #43 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  #43 (line in Coconut source)
                    y = _coconut_match_set_name_y  #43 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #43 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)
                    return _coconut_tail_call_of(_combined)(  #45 (line in Coconut source)
                                runState(self.step(a), x), runState(other.step(a), y))  #46 (line in Coconut source)

            return _coconut_lambda_0  #43 (line in Coconut source)
        return Scan(  #43 (line in Coconut source)
            lambda a: state(  #44 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(_combined(  #45 (line in Coconut source)
                    runState(self.step(a), x), runState(other.step(a), y))) for  #46 (line in Coconut source)
                [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, ))))),  #45 (line in Coconut source)
            (self.begin, other.begin))  #49 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __mappend__(self, other: Scan[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Scan[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def __mempty__() -> Scan[T.Any, T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Scan.__pure__)(mempty)  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __dimap__(  #57 (line in Coconut source)
        self,  #58 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #59 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]  #60 (line in Coconut source)
        ) -> Scan[T.Any, T.Any]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #61 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Scan[T.Any, T.Any]:  #64 (line in Coconut source)
        return Scan(  #64 (line in Coconut source)
            _coconut_base_compose(func, (State.__pure__, 0, False)), ())  #65 (line in Coconut source)


    def __andThen__(self, other: Scan[_coconut_typevar_B_0, T.Any]) -> Scan[_coconut_typevar_A_0, T.Any]:  #68 (line in Coconut source)
        def step(a: _coconut_typevar_A_0, xy: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #69 (line in Coconut source)
            x, y = xy  #70 (line in Coconut source)
            b, new_x = runState(self.step(a), x)  #71 (line in Coconut source)
            c, new_y = runState(other.step(b), y)  #72 (line in Coconut source)
            return (c, (new_x, new_y))  #73 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut_typevar_A_0": lambda: _coconut_typevar_A_0, "_coconut": lambda: _coconut, "T": lambda: T})  #69 (line in Coconut source)


        return Scan(lambda a: state(_coconut_partial(step, a)), (self.begin, other.begin))  #75 (line in Coconut source)


    def __first__(self) -> Scan[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_0, T.Any])]:  #77 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #78 (line in Coconut source)
        else:  #78 (line in Coconut source)
            @_coconut_tco  #78 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #78 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #78 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #78 (line in Coconut source)
                    a = _coconut_sentinel  #78 (line in Coconut source)
                    c = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #78 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #78 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #78 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #78 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_3[1]  #78 (line in Coconut source)
                if _coconut_match_kwargs:  #78 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
                a = _coconut_match_set_name_a  #78 (line in Coconut source)
                c = _coconut_match_set_name_c  #78 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #78 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda b: (b, c), self.step(a))  #78 (line in Coconut source)

        return Scan((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), self.begin)  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin'))  #78 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_ScanM(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #81 (line in Coconut source)
        __match_args__ = ('step', 'begin')  #81 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]', begin: 'T.Any'):  #81 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def begin(self) -> 'T.Any':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_ScanM(_coconut.NamedTuple("ScanM", [("step", '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]'), ("begin", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class ScanM(_coconut_data_fields_ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #81 (line in Coconut source)
    """
    data ScanM m a b = forall x. ScanM (a -> StateT x m b) (m x)
    """  #84 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('step', 'begin')  #81 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        step: _coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]  #81 (line in Coconut source)
        begin: T.Any  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #81 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #81 (line in Coconut source)
        __iter_getitem__ = None  #81 (line in Coconut source)

    def __fmap__(  #86 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_1]) -> ScanM[_coconut_typevar_A_1, _coconut_typevar_C_1]:  #87 (line in Coconut source)
        return ScanM(  #86 (line in Coconut source)
            _coconut_base_compose(self.step, (_coconut_partial(fmap, func), 0, False)), self.begin)  #87 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    def __pure__(x: T.Any) -> ScanM[T.Any, T.Any]:  #91 (line in Coconut source)
        return ScanM(  #91 (line in Coconut source)
            lambda _: StateT.__pure__(x), pure(()))  #92 (line in Coconut source)


    def __ap__(self, other: ScanM[_coconut_typevar_A_1, T.Any]) -> ScanM[_coconut_typevar_A_1, T.Any]:  #95 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #95 (line in Coconut source)
            else:  #95 (line in Coconut source)
                try: a = _coconut_lambda_locals_1['a'] if 'a' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #95 (line in Coconut source)
                except _coconut.NameError: pass  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(liftA2(  #97 (line in Coconut source)
                            _combined, runStateT(self.step(a), x), runStateT(other.step(a), y))) for  #98 (line in Coconut source)
                        [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #97 (line in Coconut source)
            else:  #95 (line in Coconut source)
                @_coconut_tco  #95 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #95 (line in Coconut source)
                def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
                    if TYPE_CHECKING:  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #95 (line in Coconut source)
                        x = _coconut_sentinel  #95 (line in Coconut source)
                        y = _coconut_sentinel  #95 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #95 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #95 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #95 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #95 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #95 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[1]  #95 (line in Coconut source)
                    if _coconut_match_kwargs:  #95 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)
                    y = _coconut_match_set_name_y  #95 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #95 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
                    return _coconut_tail_call_of(liftA2)(  #97 (line in Coconut source)
                                _combined, runStateT(self.step(a), x), runStateT(other.step(a), y))  #98 (line in Coconut source)

            return _coconut_lambda_2  #95 (line in Coconut source)
        return ScanM(  #95 (line in Coconut source)
            lambda a: StateT(  #96 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(liftA2(  #97 (line in Coconut source)
                    _combined, runStateT(self.step(a), x), runStateT(other.step(a), y))) for  #98 (line in Coconut source)
                [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, ))))),  #97 (line in Coconut source)
            liftA2((_coconut_comma_op), self.begin, other.begin))  #101 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __mappend__(self, other: ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #104 (line in Coconut source)
            mappend, self, other)  #105 (line in Coconut source)


    @staticmethod  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def __mempty__() -> ScanM[T.Any, T.Any]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(ScanM.__pure__)(mempty)  #109 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #111 (line in Coconut source)
        return ScanM(_coconut_base_compose(f, (self.step, 0, False), (_coconut_partial(fmap, g), 0, False)), self.begin)  #112 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #115 (line in Coconut source)
        return ScanM(  #115 (line in Coconut source)
            _coconut_base_compose(func, (StateT.__pure__, 0, False)), pure(()))  #116 (line in Coconut source)


    def __andThen__(self, other: ScanM[_coconut_typevar_B_1, T.Any]) -> ScanM[_coconut_typevar_A_1, T.Any]:  #119 (line in Coconut source)
        @_coconut_tco  #120 (line in Coconut source)
        def step(a: _coconut_typevar_A_1, xy: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #120 (line in Coconut source)
            @_coconut_tco  #121 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #121 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #121 (line in Coconut source)
                    b = _coconut_sentinel  #121 (line in Coconut source)
                    x = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #121 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #121 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #121 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((b, x))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #121 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #121 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((b, x))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5[0]  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5[1]  #121 (line in Coconut source)
                if _coconut_match_kwargs:  #121 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((b, x))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                b = _coconut_match_set_name_b  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #121 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((b, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((c, (x, y))) for [c, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #122 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
                    def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
                        if TYPE_CHECKING:  #121 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_sentinel  #121 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #121 (line in Coconut source)
                            c = _coconut_sentinel  #121 (line in Coconut source)
                            y = _coconut_sentinel  #121 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)
                        if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #121 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #121 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #121 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((c, y))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #121 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #121 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((c, y))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_6[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_6[1]  #121 (line in Coconut source)
                        if _coconut_match_kwargs:  #121 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((c, y))', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
                        c = _coconut_match_set_name_c  #121 (line in Coconut source)
                        y = _coconut_match_set_name_y  #121 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #121 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
                        return (c, (x, y))  #122 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((c, (x, y))) for [c, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4), runStateT(other.step(b), xy[1]))  #122 (line in Coconut source)

            return _coconut_tail_call_of((bind))(runStateT(self.step(a), xy[0]), (_coconut_lambda_3))  #121 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "_coconut": lambda: _coconut, "T": lambda: T})  #120 (line in Coconut source)


        return ScanM(lambda a: StateT(_coconut_partial(step, a)), liftA2((_coconut_comma_op), self.begin, other.begin))  #125 (line in Coconut source)


    def __first__(self) -> ScanM[(_coconut.typing.Tuple[_coconut_typevar_A_1, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_1, T.Any])]:  #127 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #128 (line in Coconut source)
        else:  #128 (line in Coconut source)
            @_coconut_tco  #128 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
                if TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #128 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #128 (line in Coconut source)
                    a = _coconut_sentinel  #128 (line in Coconut source)
                    c = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #128 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #128 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #128 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #128 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #128 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_7[0]  #128 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_7[1]  #128 (line in Coconut source)
                if _coconut_match_kwargs:  #128 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                a = _coconut_match_set_name_a  #128 (line in Coconut source)
                c = _coconut_match_set_name_c  #128 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #128 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda b: (b, c), self.step(a))  #128 (line in Coconut source)

        return ScanM((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), self.begin)  #128 (line in Coconut source)


    # Scanning:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin'))  #128 (line in Coconut source)

def scan(f: Scan[T.Any, T.Any], xs: T.Any) -> T.Any:  #134 (line in Coconut source)
    """
    scan :: Traversable t => Scan a b -> t a -> t b
    -- replaces each element with its result, from the left
    """  #138 (line in Coconut source)
    return mapAccumL(_step_of(f), f.begin, xs)[1]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #134 (line in Coconut source)


def scanr(f: Scan[T.Any, T.Any], xs: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    scanr :: Traversable t => Scan a b -> t a -> t b
    -- replaces each element with its result, from the right
    """  #146 (line in Coconut source)
    return mapAccumR(_step_of(f), f.begin, xs)[1]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #142 (line in Coconut source)


def _step_of(f: Scan[T.Any, T.Any]) -> _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #150 (line in Coconut source)
    return lambda x, a: runState(f.step(a), x)[::-1]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step_of)  #150 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def scanM(f: ScanM[T.Any, T.Any], xs: T.Any) -> T.Any:  #154 (line in Coconut source)
    """
    scanM :: (Traversable t, Monad m) => ScanM m a b -> t a -> m (t b)
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of((bind))(f.begin, _coconut_partial(evalStateT, traverse(f.step, xs)))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #154 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #161 (line in Coconut source)

def prescan(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> Scan[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #161 (line in Coconut source)
    """
    prescan :: Fold a b -> Scan a b
    -- the fold's result before each element
    """  #165 (line in Coconut source)
    return Scan(lambda a: state(lambda x: (f.done(x), f.step(x, a))), f.begin)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescan)  #161 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #169 (line in Coconut source)

def postscan(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> Scan[_coconut_typevar_A_3, _coconut_typevar_B_3]:  #169 (line in Coconut source)
    """
    postscan :: Fold a b -> Scan a b
    -- the fold's result after each element
    """  #173 (line in Coconut source)
    return Scan(lambda a: state(lambda x: (lift((_coconut_comma_op), f.done, ident))(f.step(x, a))), f.begin)  #174 (line in Coconut source)


# Utilities:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscan)  #169 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Scan[T.Any, T.Any]) -> T.Any:  #180 (line in Coconut source)
    """
    purely :: (forall x. (a -> State x b) -> x -> r) -> Scan a b -> r
    -- for functions that take the parts of a scan separately
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Scan[T.Any, T.Any]) -> T.Any:  #188 (line in Coconut source)
    """
    purely_ :: (forall x. (x -> a -> (x, b)) -> x -> r) -> Scan a b -> r
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(func)(_step_of(f), f.begin)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def impurely(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> T.Any:  #195 (line in Coconut source)
    """
    impurely :: (forall x. (a -> StateT x m b) -> m x -> r) -> ScanM m a b -> r
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def impurely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> T.Any:  #202 (line in Coconut source)
    """
    impurely_ :: Monad m => (forall x. (x -> a -> m (x, b)) -> m x -> r) -> ScanM m a b -> r
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(func)(lambda x, a: (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), runStateT(f.step(a), x)), f.begin)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely_)  #202 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #209 (line in Coconut source)

def generalize(f: Scan[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> ScanM[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #209 (line in Coconut source)
    """
    generalize :: Monad m => Scan a b -> ScanM m a b
    """  #212 (line in Coconut source)
    return ScanM(lambda a: StateT(_coconut_base_compose(_coconut_partial(runState, f.step(a)), (pure, 0, False))), pure(f.begin))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #209 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #216 (line in Coconut source)

def simplify(f: ScanM[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> Scan[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #216 (line in Coconut source)
    """
    simplify :: ScanM Identity a b -> Scan a b
    """  #219 (line in Coconut source)
    return Scan(lambda a: state(_coconut_base_compose(_coconut_partial(runStateT, f.step(a)), (_identity, 0, False))), _identity(f.begin))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #216 (line in Coconut source)


def hoists(func: _coconut.typing.Callable[[T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> ScanM[T.Any, T.Any]:  #223 (line in Coconut source)
    """
    hoists :: (forall x. m x -> n x) -> ScanM m a b -> ScanM n a b
    """  #226 (line in Coconut source)
    return ScanM(lambda a: StateT(_coconut_base_compose(_coconut_partial(runStateT, f.step(a)), (func, 0, False))), func(f.begin))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoists)  #223 (line in Coconut source)


def arrM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #230 (line in Coconut source)
    """
    arrM :: Monad m => (b -> m c) -> ScanM m b c
    """  #233 (line in Coconut source)
    return ScanM(  #234 (line in Coconut source)
        lambda b: StateT(  #235 (line in Coconut source)
            lambda x: (fmap)(lambda c: (c, x), func(b))),  #236 (line in Coconut source)
        pure(()))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrM)  #230 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #242 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_6], f: Scan[_coconut_typevar_B_6, _coconut_typevar_R_0]) -> Scan[_coconut_typevar_A_6, _coconut_typevar_R_0]:  #242 (line in Coconut source)
    """
    premap :: (a -> b) -> Scan b r -> Scan a r
    """  #245 (line in Coconut source)
    return Scan(_coconut_base_compose(func, (f.step, 0, False)), f.begin)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #242 (line in Coconut source)


def premapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> ScanM[T.Any, T.Any]:  #249 (line in Coconut source)
    """
    premapM :: Monad m => (a -> m b) -> ScanM m b r -> ScanM m a r
    """  #252 (line in Coconut source)
    return ScanM(  #253 (line in Coconut source)
        lambda a: StateT(  #254 (line in Coconut source)
            lambda x: (bind)(func(a), (lambda b: runStateT(f.step(b), x)))),  #255 (line in Coconut source)
        f.begin)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premapM)  #249 (line in Coconut source)


__all__ = [  #261 (line in Coconut source)
    "Scan",  #262 (line in Coconut source)
    "ScanM",  #263 (line in Coconut source)
    "scan",  #264 (line in Coconut source)
    "scanM",  #265 (line in Coconut source)
    "scanr",  #266 (line in Coconut source)
    "prescan",  #267 (line in Coconut source)
    "postscan",  #268 (line in Coconut source)
    "purely",  #269 (line in Coconut source)
    "purely_",  #270 (line in Coconut source)
    "impurely",  #271 (line in Coconut source)
    "impurely_",  #272 (line in Coconut source)
    "generalize",  #273 (line in Coconut source)
    "simplify",  #274 (line in Coconut source)
    "hoists",  #275 (line in Coconut source)
    "arrM",  #276 (line in Coconut source)
    "premap",  #277 (line in Coconut source)
    "premapM"]  #278 (line in Coconut source)
