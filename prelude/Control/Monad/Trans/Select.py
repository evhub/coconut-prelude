#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a8a723b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Select.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Select: the selection monad transformer SelectT, for
search and games: an action picks its result knowing how good each choice
will turn out to be once the rest of the block has run.

    @do
    async def closest() -> Select[int, (int; int)]:
        x = await select(argmin$(?, range(10)))
        y = await select(argmin$(?, range(10)))
        return pure((x, y))
    runSelect(closest(), def ((x, y)) => abs(x * y - 42)) == (6, 7)

where argmin(score, xs) = min(xs, key=score). Each choice reruns the rest of
the block for every option that it scores, so this explores the whole tree.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import Pure  #19 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #20 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_SelectT(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('run',)  #23 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]') -> 'SelectT[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_SelectT(_coconut.NamedTuple("SelectT", [("run", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class SelectT(_coconut_data_fields_SelectT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    newtype SelectT r m a = SelectT ((a -> m r) -> m a)
    -- SelectT(func) wraps a function that picks an a, given how to score
    --  one (both in the inner monad)
    """  #28 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('run',)  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> SelectT[T.Any, T.Any, _coconut_typevar_B_0]:  #30 (line in Coconut source)
        return SelectT(lambda _: pure(x))  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __fmap__(self,  #32 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> SelectT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #33 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #32 (line in Coconut source)
            lambda a: SelectT(lambda _: pure(func(a))))  #33 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], SelectT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> SelectT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #36 (line in Coconut source)
        _coconut_where_best_0 = lambda a, score: runSelectT(func(a), score)  #42 (line in Coconut source)

        return SelectT(  #37 (line in Coconut source)
            lambda score: (bind)(self.run(lambda a: (bind)(_coconut_where_best_0(a, score), score)),  #38 (line in Coconut source)
                (lambda a: _coconut_where_best_0(a, score))))  #39 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __fail__(msg: str) -> SelectT:  #45 (line in Coconut source)
        from prelude.base.classes import fail  #46 (line in Coconut source)
        return SelectT(lambda _: fail(msg))  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __empty__() -> SelectT:  #50 (line in Coconut source)
        from prelude.base.classes import empty  #51 (line in Coconut source)
        return SelectT(lambda _: empty)  #52 (line in Coconut source)


    def __alt__(self, other: SelectT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> SelectT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #54 (line in Coconut source)
        from prelude.base.classes import alt  #55 (line in Coconut source)
        return SelectT(lambda score: alt(runSelectT(self, score), runSelectT(other, score)))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    def __lift__(m: T.Any) -> SelectT:  #59 (line in Coconut source)
        return SelectT(lambda _: m)  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __liftIO__(io: T.Any) -> SelectT:  #62 (line in Coconut source)
        return SelectT(lambda _: liftIO(io))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __select__(func: T.Any) -> SelectT:  #65 (line in Coconut source)
        return _coconut_tail_call_of(select)(func)  #65 (line in Coconut source)


    def __repr__(self) -> str:  #67 (line in Coconut source)
        return "<SelectT>"  #67 (line in Coconut source)


    #: Select r is SelectT r Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #67 (line in Coconut source)

_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)
if TYPE_CHECKING:  #71 (line in Coconut source)
    Select = _coconut.TypeAliasType("Select", 'SelectT[_coconut_typevar_R_1, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_R_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    Select = _coconut_type_alias('Select', 'SelectT[_coconut_typevar_R_1, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_R_1, _coconut_typevar_A_1,))  #71 (line in Coconut source)



@_coconut_tco  #74 (line in Coconut source)
def runSelectT(m: T.Any, score: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #74 (line in Coconut source)
    """
    runSelectT :: SelectT r m a -> (a -> m r) -> m a
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(((asTypeOf)(m, SelectT.__pure__(None))).run)(score)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSelectT)  #74 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)

def select(func: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_R_2]], _coconut_typevar_A_2]) -> SelectT[_coconut_typevar_R_2, T.Any, _coconut_typevar_A_2]:  #81 (line in Coconut source)
    """
    select :: ((a -> r) -> a) -> Select r a
    -- the scores that func sees are plain values, as are its results
    """  #85 (line in Coconut source)
    return SelectT(lambda score: pure(func(lambda x: _unPure(score(x)))))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #81 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def runSelect(m: SelectT[_coconut_typevar_R_3, T.Any, _coconut_typevar_A_3], score: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_R_3]) -> _coconut_typevar_A_3:  #89 (line in Coconut source)
    """
    runSelect :: Select r a -> (a -> r) -> a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_unPure)(runSelectT(m, _coconut_base_compose(score, (pure, 0, False))))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSelect)  #89 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    def _unPure(m: T.Any) -> T.Any:  #96 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #98 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(m))[0]  #98 (line in Coconut source)
            return x  #98 (line in Coconut source)
        raise TypeError(f"Select: expected no effects (use SelectT), but got {m!r}")  #100 (line in Coconut source)


else:  #96 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #96 (line in Coconut source)
    def _unPure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #98 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #98 (line in Coconut source)
                        _coconut_match_check_0 = None  #98 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Pure, 'Pure', 1, ())  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)

                return x  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #99 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                m = _coconut_match_set_name_m  #99 (line in Coconut source)

                raise TypeError(f"Select: expected no effects (use SelectT), but got {m!r}")  #100 (line in Coconut source)



        if not _coconut_match_check_0:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unPure', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #96 (line in Coconut source)




def mapSelectT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> SelectT:  #103 (line in Coconut source)
    """
    mapSelectT :: (m a -> m a) -> SelectT r m a -> SelectT r m a
    """  #106 (line in Coconut source)
    return SelectT(lambda score: func(runSelectT(m, score)))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSelectT)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def mapSelect(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> SelectT:  #110 (line in Coconut source)
    """
    mapSelect :: (a -> a) -> Select r a -> Select r a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(mapSelectT)(_coconut_partial(fmap, func), m)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSelect)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def selectToContT(m: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    selectToContT :: Monad m => SelectT r m a -> ContT r m a
    """  #120 (line in Coconut source)
    from prelude.Control.Monad.Trans.Cont import ContT  #121 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: (bind)(runSelectT(m, k), k))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectToContT)  #117 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "SelectT",  #126 (line in Coconut source)
    "Select",  #127 (line in Coconut source)
    "runSelectT",  #128 (line in Coconut source)
    "select",  #129 (line in Coconut source)
    "runSelect",  #130 (line in Coconut source)
    "mapSelectT",  #131 (line in Coconut source)
    "selectToContT",  #132 (line in Coconut source)
    "mapSelect"]  #133 (line in Coconut source)
