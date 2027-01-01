#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf5874e82

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/State/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.State: the StateT monad transformer, which adds a
state to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC_reset  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #22 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_StateT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('action',)  #31 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'StateT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def action(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_StateT(_coconut.NamedTuple("StateT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class StateT(_coconut_data_fields_StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    newtype StateT s m a = StateT {runStateT :: s -> m (a, s)}
    -- StateT(func) wraps a function from a state to an inner monadic
    --  (result, new state) pair; binds are run by a loop, so long chains
    --  of binds run in constant stack space when the inner monad is pure
    --  or stack-safe itself (like IO)
    """  #38 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('action',)  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        action: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)

    @staticmethod  #39 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> StateT[T.Any, T.Any, _coconut_typevar_B_0]:  #40 (line in Coconut source)
        return StateT(lambda s: pure((x, s)))  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: StateT(lambda s: pure((func(a), s))))  #43 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #45 (line in Coconut source)
        return StateT(Bind(self, func))  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __fail__(msg: str) -> StateT:  #51 (line in Coconut source)
        from prelude.base.classes import fail  #52 (line in Coconut source)
        return StateT(lambda _: fail(msg))  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __empty__() -> StateT:  #56 (line in Coconut source)
        return StateT(lambda _: empty)  #56 (line in Coconut source)


    def __alt__(self, other: StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> StateT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #58 (line in Coconut source)
        return StateT(  #58 (line in Coconut source)
            lambda s: alt(runStateT(self, s), runStateT(other, s)))  #59 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __lift__(m: T.Any) -> StateT:  #63 (line in Coconut source)
        return StateT(lambda s: fmap(lambda a: (a, s), m))  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __liftIO__(io: T.Any) -> StateT:  #66 (line in Coconut source)
        return _coconut_tail_call_of(StateT.__lift__)(liftIO(io))  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __state__(func: T.Any) -> StateT:  #69 (line in Coconut source)
        return StateT(lambda s: pure(func(s)))  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __controlT__(func: T.Any) -> StateT:  #72 (line in Coconut source)
        return StateT(lambda s: func(_coconut_complex_partial(runStateT, {1: s}, 2, ())))  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #75 (line in Coconut source)


    def __repr__(self) -> str:  #77 (line in Coconut source)
        return "<StateT>"  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #77 (line in Coconut source)

_nullStateT: StateT = StateT(lambda s: pure((None, s)))  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def asStateT(m: T.Any) -> StateT:  #83 (line in Coconut source)
    """
    asStateT :: StateT s m a -> StateT s m a
    -- resolves placeholders like pure(x) and lift(m) to StateT
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullStateT)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStateT)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _run(m: StateT, s: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #91 (line in Coconut source)
    while True:  #91 (line in Coconut source)
        _coconut_match_to_0 = m.action  #92 (line in Coconut source)
        _coconut_match_check_0 = False  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #92 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #92 (line in Coconut source)
            inner = _coconut.unmatched  #92 (line in Coconut source)
            cont = _coconut.unmatched  #92 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #92 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #92 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #92 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #92 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #92 (line in Coconut source)
                _coconut_match_check_0 = True  #92 (line in Coconut source)
        if _coconut_match_check_0:  #92 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #92 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #92 (line in Coconut source)
        if _coconut_match_check_0:  #92 (line in Coconut source)
            try:  #93 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #93 (line in Coconut source)
            except _coconut.NameError:  #93 (line in Coconut source)
                _coconut_tre_check_0 = False  #93 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #93 (line in Coconut source)
                (m, s, conts,) = (asStateT(inner), s, (cont, conts),)  #93 (line in Coconut source)
                continue  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(inner), s, (cont, conts))  #93 (line in Coconut source)

        elif TYPE_CHECKING:  #93 (line in Coconut source)
            assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #93 (line in Coconut source)
        result = m.action(s)  #94 (line in Coconut source)
        if not conts:  #95 (line in Coconut source)
            return result  #96 (line in Coconut source)
        next_cont, rest = conts  #97 (line in Coconut source)
        _coconut_match_to_1 = result  #98 (line in Coconut source)
        _coconut_match_check_1 = False  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut.unmatched  #98 (line in Coconut source)
            a = _coconut.unmatched  #98 (line in Coconut source)
            new_s = _coconut.unmatched  #98 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #98 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #98 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #98 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #98 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_2[0]  #98 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_2[1]  #98 (line in Coconut source)
                    _coconut_match_check_1 = True  #98 (line in Coconut source)
        if _coconut_match_check_1:  #98 (line in Coconut source)
            a = _coconut_match_set_name_a  #98 (line in Coconut source)
            new_s = _coconut_match_set_name_new_s  #98 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #98 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
        if _coconut_match_check_1:  #98 (line in Coconut source)
            try:  #99 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #99 (line in Coconut source)
            except _coconut.NameError:  #99 (line in Coconut source)
                _coconut_tre_check_0 = False  #99 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #99 (line in Coconut source)
                (m, s, conts,) = (asStateT(next_cont(a)), new_s, rest,)  #99 (line in Coconut source)
                continue  #99 (line in Coconut source)
            else:  #99 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), new_s, rest)  #99 (line in Coconut source)

        @_coconut_tco  #100 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #100 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #100 (line in Coconut source)
                a = _coconut.unmatched  #100 (line in Coconut source)
                s2 = _coconut.unmatched  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, s2))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #100 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, s2))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #100 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_3[1]  #100 (line in Coconut source)
            if _coconut_match_kwargs:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, s2))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            a = _coconut_match_set_name_a  #100 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #100 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #100 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asStateT(next_cont(a)), s2, rest)  #100 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_0))  #100 (line in Coconut source)
        return None  #91 (line in Coconut source)


_coconut_recursive_func_0 = _run  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #91 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def runStateT(m: T.Any, s: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    runStateT :: StateT s m a -> s -> m (a, s)
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asStateT(m), s, ())  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateT)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def evalStateT(m: T.Any, s: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    evalStateT :: Monad m => StateT s m a -> s -> m a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), runStateT(m, s))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStateT)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def execStateT(m: T.Any, s: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    execStateT :: Monad m => StateT s m a -> s -> m s
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runStateT(m, s))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateT)  #117 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #124 (line in Coconut source)

def state(func: _coconut.typing.Callable[[_coconut_typevar_S_1], (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_S_1])]) -> StateT[_coconut_typevar_S_1, T.Any, _coconut_typevar_A_1]:  #124 (line in Coconut source)
    """
    state :: Monad m => (s -> (a, s)) -> StateT s m a
    """  #127 (line in Coconut source)
    return StateT(lambda s: pure(func(s)))  #128 (line in Coconut source)


#: get :: Monad m => StateT s m s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #124 (line in Coconut source)


get: StateT = StateT(lambda s: pure((s, s)))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #135 (line in Coconut source)

def put(s: _coconut_typevar_S_2) -> StateT[_coconut_typevar_S_2, T.Any, Unit]:  #135 (line in Coconut source)
    """
    put :: Monad m => s -> StateT s m ()
    """  #138 (line in Coconut source)
    return StateT(lambda _: pure(((), s)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #135 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #142 (line in Coconut source)

def modify(func: _coconut.typing.Callable[[_coconut_typevar_S_3], _coconut_typevar_S_3]) -> StateT[_coconut_typevar_S_3, T.Any, Unit]:  #142 (line in Coconut source)
    """
    modify :: Monad m => (s -> s) -> StateT s m ()
    """  #145 (line in Coconut source)
    return StateT(lambda s: pure(((), func(s))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #142 (line in Coconut source)


modify_ = modify  #149 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #152 (line in Coconut source)

def gets(func: _coconut.typing.Callable[[_coconut_typevar_S_4], _coconut_typevar_A_2]) -> StateT[_coconut_typevar_S_4, T.Any, _coconut_typevar_A_2]:  #152 (line in Coconut source)
    """
    gets :: Monad m => (s -> a) -> StateT s m a
    """  #155 (line in Coconut source)
    return StateT(lambda s: pure((func(s), s)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #152 (line in Coconut source)


def mapStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #159 (line in Coconut source)
    """
    mapStateT :: (m (a, s) -> n (b, s)) -> StateT s m a -> StateT s n b
    """  #162 (line in Coconut source)
    return StateT(lambda s: func(runStateT(m, s)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapStateT)  #159 (line in Coconut source)


def withStateT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> StateT:  #166 (line in Coconut source)
    """
    withStateT :: (s -> s) -> StateT s m a -> StateT s m a
    """  #169 (line in Coconut source)
    return StateT(lambda s: runStateT(m, func(s)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStateT)  #166 (line in Coconut source)


def modifyM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateT:  #173 (line in Coconut source)
    """
    modifyM :: Monad m => (s -> m s) -> StateT s m ()
    """  #176 (line in Coconut source)
    return StateT(lambda s: fmap(lambda new_s: ((), new_s), func(s)))  #177 (line in Coconut source)


# State s = StateT s Identity (Control.Monad.State has a faster State type):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyM)  #173 (line in Coconut source)


State = StateT  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def runState(m: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #185 (line in Coconut source)
    """
    runState :: State s a -> s -> (a, s)
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runStateT(m, s))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runState)  #185 (line in Coconut source)


def evalState(m: T.Any, s: T.Any) -> T.Any:  #192 (line in Coconut source)
    """
    evalState :: State s a -> s -> a
    """  #195 (line in Coconut source)
    return runState(m, s)[0]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalState)  #192 (line in Coconut source)


def execState(m: T.Any, s: T.Any) -> T.Any:  #199 (line in Coconut source)
    """
    execState :: State s a -> s -> s
    """  #202 (line in Coconut source)
    return runState(m, s)[1]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execState)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def mapState(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> StateT:  #206 (line in Coconut source)
    """
    mapState :: ((a, s) -> (b, s)) -> State s a -> State s b
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(mapStateT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapState)  #206 (line in Coconut source)


withState = withStateT  #213 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (StateT m) a b
#: -- where a' is what the inner monad returns for an a
#: --  (escaping goes back to the state that callCC was called in)
liftCallCC = _coconut_partial(_lift_callCC_reset, StateT)  #221 (line in Coconut source)

#: liftCallCC' :: CallCC m a' b' -> CallCC (StateT m) a b
#: -- like liftCallCC, but escaping keeps the current state
liftCallCC_ = _coconut_partial(_lift_callCC, StateT)  #225 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (StateT m) a
liftCatch = _coconut_partial(_lift_catch, StateT)  #228 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (StateT m) a
liftListen = _coconut_partial(_lift_listen, StateT)  #231 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (StateT m) a
liftPass = _coconut_partial(_lift_pass, StateT)  #234 (line in Coconut source)


__all__ = [  #237 (line in Coconut source)
    "StateT",  #238 (line in Coconut source)
    "asStateT",  #239 (line in Coconut source)
    "runStateT",  #240 (line in Coconut source)
    "evalStateT",  #241 (line in Coconut source)
    "execStateT",  #242 (line in Coconut source)
    "state",  #243 (line in Coconut source)
    "get",  #244 (line in Coconut source)
    "put",  #245 (line in Coconut source)
    "modify",  #246 (line in Coconut source)
    "modify_",  #247 (line in Coconut source)
    "gets",  #248 (line in Coconut source)
    "mapStateT",  #249 (line in Coconut source)
    "withStateT",  #250 (line in Coconut source)
    "modifyM",  #251 (line in Coconut source)
    "State",  #252 (line in Coconut source)
    "runState",  #253 (line in Coconut source)
    "evalState",  #254 (line in Coconut source)
    "execState",  #255 (line in Coconut source)
    "mapState",  #256 (line in Coconut source)
    "withState",  #257 (line in Coconut source)
    "liftCallCC",  #258 (line in Coconut source)
    "liftCallCC_",  #259 (line in Coconut source)
    "liftCatch",  #260 (line in Coconut source)
    "liftListen",  #261 (line in Coconut source)
    "liftPass"]  #262 (line in Coconut source)
