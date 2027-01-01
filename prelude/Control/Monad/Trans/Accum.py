#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbab5c93c

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Accum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Accum: the AccumT monad transformer, a writer that can
read what has been written so far (or a state that only grows): look gives
the history, and add appends to it.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #24 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #25 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_AccumT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('action',)  #33 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'AccumT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def action(self) -> 'T.Any':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_AccumT(_coconut.NamedTuple("AccumT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class AccumT(_coconut_data_fields_AccumT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    newtype AccumT w m a = AccumT (w -> m (a, w))
    -- AccumT(func) wraps a function from the history to an inner monadic
    --  (result, what to add to the history) pair; binds are run by a loop,
    --  so long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself (like IO)
    """  #40 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('action',)  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        action: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #33 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #33 (line in Coconut source)
        __iter_getitem__ = None  #33 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> AccumT[T.Any, T.Any, _coconut_typevar_B_0]:  #42 (line in Coconut source)
        return AccumT(lambda _: pure((x, mempty)))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __fmap__(self,  #44 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> AccumT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #44 (line in Coconut source)
            lambda a: AccumT.__pure__(func(a)))  #45 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], AccumT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> AccumT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #48 (line in Coconut source)
        return AccumT(Bind(self, func))  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __fail__(msg: str) -> AccumT:  #54 (line in Coconut source)
        from prelude.base.classes import fail  #55 (line in Coconut source)
        return AccumT(lambda _: fail(msg))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    def __empty__() -> AccumT:  #59 (line in Coconut source)
        return AccumT(lambda _: empty)  #59 (line in Coconut source)


    def __alt__(self, other: AccumT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> AccumT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #61 (line in Coconut source)
        return AccumT(  #61 (line in Coconut source)
            lambda w: alt(runAccumT(self, w), runAccumT(other, w)))  #62 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __lift__(m: T.Any) -> AccumT:  #66 (line in Coconut source)
        return AccumT(lambda _: fmap(lambda a: (a, mempty), m))  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __liftIO__(io: T.Any) -> AccumT:  #69 (line in Coconut source)
        return _coconut_tail_call_of(AccumT.__lift__)(liftIO(io))  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __accum__(func: T.Any) -> AccumT:  #72 (line in Coconut source)
        return AccumT(_coconut_base_compose(func, (pure, 0, False)))  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __controlT__(func: T.Any) -> AccumT:  #75 (line in Coconut source)
        return AccumT(lambda w: func(_coconut_complex_partial(runAccumT, {1: w}, 2, ())))  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #78 (line in Coconut source)


    def __repr__(self) -> str:  #80 (line in Coconut source)
        return "<AccumT>"  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #80 (line in Coconut source)

_nullAccumT: AccumT = AccumT.__pure__(None)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def asAccumT(m: T.Any) -> AccumT:  #86 (line in Coconut source)
    """
    asAccumT :: AccumT w m a -> AccumT w m a
    -- resolves placeholders like pure(x) and lift(m) to AccumT
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullAccumT)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asAccumT)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _run(m: AccumT, history: T.Any, added: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #94 (line in Coconut source)
    while True:  #94 (line in Coconut source)
        _coconut_match_to_0 = m.action  #95 (line in Coconut source)
        _coconut_match_check_0 = False  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #95 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #95 (line in Coconut source)
            inner = _coconut.unmatched  #95 (line in Coconut source)
            cont = _coconut.unmatched  #95 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #95 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #95 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #95 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #95 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #95 (line in Coconut source)
                _coconut_match_check_0 = True  #95 (line in Coconut source)
        if _coconut_match_check_0:  #95 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #95 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #95 (line in Coconut source)
        if _coconut_match_check_0:  #95 (line in Coconut source)
            try:  #96 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #96 (line in Coconut source)
            except _coconut.NameError:  #96 (line in Coconut source)
                _coconut_tre_check_0 = False  #96 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #96 (line in Coconut source)
                (m, history, added, conts,) = (asAccumT(inner), history, added, (cont, conts),)  #96 (line in Coconut source)
                continue  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asAccumT(inner), history, added, (cont, conts))  #96 (line in Coconut source)

        elif TYPE_CHECKING:  #96 (line in Coconut source)
            assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #96 (line in Coconut source)
        result = m.action(history)  #97 (line in Coconut source)
        if not conts:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, mappend(added, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #99 (line in Coconut source)
            else:  #99 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #99 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
                    if TYPE_CHECKING:  #99 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut.unmatched  #99 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut.unmatched  #99 (line in Coconut source)
                        a = _coconut.unmatched  #99 (line in Coconut source)
                        w = _coconut.unmatched  #99 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #99 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #99 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #99 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #99 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_1[1]  #99 (line in Coconut source)
                    if _coconut_match_kwargs:  #99 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)
                    a = _coconut_match_set_name_a  #99 (line in Coconut source)
                    w = _coconut_match_set_name_w  #99 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #99 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
                    return (a, mappend(added, w))  #99 (line in Coconut source)

            return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, mappend(added, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), result)  #99 (line in Coconut source)
        next_cont, rest = conts  #100 (line in Coconut source)
        _coconut_match_to_1 = result  #101 (line in Coconut source)
        _coconut_match_check_1 = False  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #101 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #101 (line in Coconut source)
            a = _coconut.unmatched  #101 (line in Coconut source)
            w = _coconut.unmatched  #101 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #101 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #101 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #101 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #101 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #101 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_3[1]  #101 (line in Coconut source)
                    _coconut_match_check_1 = True  #101 (line in Coconut source)
        if _coconut_match_check_1:  #101 (line in Coconut source)
            a = _coconut_match_set_name_a  #101 (line in Coconut source)
            w = _coconut_match_set_name_w  #101 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #101 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
        if _coconut_match_check_1:  #101 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asAccumT(next_cont(a)), mappend(history, w), mappend(added, w), rest)  #102 (line in Coconut source)
        @_coconut_tco  #103 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #103 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_set_name_a2 = _coconut.unmatched  #103 (line in Coconut source)
                _coconut_match_set_name_w2 = _coconut.unmatched  #103 (line in Coconut source)
                a2 = _coconut.unmatched  #103 (line in Coconut source)
                w2 = _coconut.unmatched  #103 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a2, w2))', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #103 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a2, w2))', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)
            _coconut_match_set_name_a2 = _coconut_match_temp_4[0]  #103 (line in Coconut source)
            _coconut_match_set_name_w2 = _coconut_match_temp_4[1]  #103 (line in Coconut source)
            if _coconut_match_kwargs:  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a2, w2))', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)
            a2 = _coconut_match_set_name_a2  #103 (line in Coconut source)
            w2 = _coconut_match_set_name_w2  #103 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #103 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a2, w2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asAccumT(next_cont(a2)), mappend(history, w2), mappend(added, w2), rest)  #104 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_1))  #103 (line in Coconut source)
        return None  #94 (line in Coconut source)


_coconut_recursive_func_0 = _run  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #94 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def runAccumT(m: T.Any, w: T.Any) -> T.Any:  #107 (line in Coconut source)
    """
    runAccumT :: AccumT w m a -> w -> m (a, w)
    -- given the initial history, the result and what was added to it
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asAccumT(m), w, mempty, ())  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAccumT)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def execAccumT(m: T.Any, w: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    execAccumT :: Monad m => AccumT w m a -> w -> m w
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runAccumT(m, w))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execAccumT)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def evalAccumT(m: T.Any, w: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    evalAccumT :: (Monad m, Monoid w) => AccumT w m a -> w -> m a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), runAccumT(m, w))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAccumT)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def runAccum(m: T.Any, w: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #129 (line in Coconut source)
    """
    runAccum :: Accum w a -> w -> (a, w)
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runAccumT(m, w))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAccum)  #129 (line in Coconut source)


def execAccum(m: T.Any, w: T.Any) -> T.Any:  #136 (line in Coconut source)
    """
    execAccum :: Accum w a -> w -> w
    """  #139 (line in Coconut source)
    return runAccum(m, w)[1]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execAccum)  #136 (line in Coconut source)


def evalAccum(m: T.Any, w: T.Any) -> T.Any:  #143 (line in Coconut source)
    """
    evalAccum :: Monoid w => Accum w a -> w -> a
    """  #146 (line in Coconut source)
    return runAccum(m, w)[0]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAccum)  #143 (line in Coconut source)


def mapAccumT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> AccumT:  #150 (line in Coconut source)
    """
    mapAccumT :: (m (a, w) -> n (b, w)) -> AccumT w m a -> AccumT w n b
    """  #153 (line in Coconut source)
    return AccumT(lambda w: func(runAccumT(m, w)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumT)  #150 (line in Coconut source)


_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #157 (line in Coconut source)

def accum(func: _coconut.typing.Callable[[_coconut_typevar_W_1], (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_W_1])]) -> AccumT[_coconut_typevar_W_1, T.Any, _coconut_typevar_A_1]:  #157 (line in Coconut source)
    """
    accum :: Monad m => (w -> (a, w)) -> AccumT w m a
    """  #160 (line in Coconut source)
    return AccumT(_coconut_base_compose(func, (pure, 0, False)))  #161 (line in Coconut source)


#: look :: (Monoid w, Monad m) => AccumT w m w
if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #157 (line in Coconut source)


look: AccumT = AccumT(lambda w: pure((w, mempty)))  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #168 (line in Coconut source)

def looks(func: _coconut.typing.Callable[[_coconut_typevar_W_2], _coconut_typevar_A_2]) -> AccumT[_coconut_typevar_W_2, T.Any, _coconut_typevar_A_2]:  #168 (line in Coconut source)
    """
    looks :: (Monoid w, Monad m) => (w -> a) -> AccumT w m a
    """  #171 (line in Coconut source)
    return AccumT(lambda w: pure((func(w), mempty)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks)  #168 (line in Coconut source)


_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #175 (line in Coconut source)

def add(w: _coconut_typevar_W_3) -> AccumT[_coconut_typevar_W_3, T.Any, Unit]:  #175 (line in Coconut source)
    """
    add :: Monad m => w -> AccumT w m ()
    """  #178 (line in Coconut source)
    return AccumT(lambda _: pure(((), w)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #175 (line in Coconut source)


def readerToAccumT(m: T.Any) -> AccumT:  #182 (line in Coconut source)
    """
    readerToAccumT :: (Functor m, Monoid w) => ReaderT w m a -> AccumT w m a
    """  #185 (line in Coconut source)
    from prelude.Control.Monad.Trans.Reader import runReaderT  #186 (line in Coconut source)
    return AccumT(lambda w: fmap(lambda a: (a, mempty), runReaderT(m, w)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readerToAccumT)  #182 (line in Coconut source)


def writerToAccumT(m: T.Any) -> AccumT:  #190 (line in Coconut source)
    """
    writerToAccumT :: WriterT w m a -> AccumT w m a
    """  #193 (line in Coconut source)
    from prelude.Control.Monad.Trans.Writer import runWriterT  #194 (line in Coconut source)
    return AccumT(lambda _: runWriterT(m))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerToAccumT)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def accumToStateT(m: T.Any) -> T.Any:  #198 (line in Coconut source)
    """
    accumToStateT :: (Functor m, Monoid s) => AccumT s m a -> StateT s m a
    """  #201 (line in Coconut source)
    from prelude.Control.Monad.Trans.State import StateT  #202 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #203 (line in Coconut source)
        else:  #203 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #203 (line in Coconut source)
            except _coconut.NameError: pass  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((a, mappend(s, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #203 (line in Coconut source)
        else:  #203 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #203 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
                if TYPE_CHECKING:  #203 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut.unmatched  #203 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #203 (line in Coconut source)
                    a = _coconut.unmatched  #203 (line in Coconut source)
                    w = _coconut.unmatched  #203 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #203 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #203 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #203 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_5[0]  #203 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_5[1]  #203 (line in Coconut source)
                if _coconut_match_kwargs:  #203 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
                a = _coconut_match_set_name_a  #203 (line in Coconut source)
                w = _coconut_match_set_name_w  #203 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #203 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
                return (a, mappend(s, w))  #203 (line in Coconut source)

        return _coconut_lambda_2  #203 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: fmap((((lambda _coconut_lambda_arg_0: ([((a, mappend(s, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, ))))), runAccumT(m, s)))  #203 (line in Coconut source)


#: Accum w is AccumT w Identity
if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumToStateT)  #198 (line in Coconut source)


_coconut_typevar_W_4 = _coconut.typing.TypeVar("_coconut_typevar_W_4", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #207 (line in Coconut source)
if TYPE_CHECKING:  #207 (line in Coconut source)
    Accum = _coconut.TypeAliasType("Accum", 'AccumT[_coconut_typevar_W_4, Identity, _coconut_typevar_A_3]', type_params=(_coconut_typevar_W_4, _coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    Accum = _coconut_type_alias('Accum', 'AccumT[_coconut_typevar_W_4, Identity, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_W_4, _coconut_typevar_A_3,))  #207 (line in Coconut source)



@_coconut_tco  #210 (line in Coconut source)
def mapAccum(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> AccumT:  #210 (line in Coconut source)
    """
    mapAccum :: ((a, w) -> (b, w)) -> Accum w a -> Accum w b
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #214 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (AccumT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #210 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, AccumT)  #221 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (AccumT m) a
liftCatch = _coconut_partial(_lift_catch, AccumT)  #224 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (AccumT m) a
liftListen = _coconut_partial(_lift_listen, AccumT)  #227 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (AccumT m) a
liftPass = _coconut_partial(_lift_pass, AccumT)  #230 (line in Coconut source)


__all__ = [  #233 (line in Coconut source)
    "AccumT",  #234 (line in Coconut source)
    "asAccumT",  #235 (line in Coconut source)
    "runAccumT",  #236 (line in Coconut source)
    "execAccumT",  #237 (line in Coconut source)
    "evalAccumT",  #238 (line in Coconut source)
    "runAccum",  #239 (line in Coconut source)
    "execAccum",  #240 (line in Coconut source)
    "evalAccum",  #241 (line in Coconut source)
    "mapAccumT",  #242 (line in Coconut source)
    "accum",  #243 (line in Coconut source)
    "look",  #244 (line in Coconut source)
    "looks",  #245 (line in Coconut source)
    "add",  #246 (line in Coconut source)
    "readerToAccumT",  #247 (line in Coconut source)
    "writerToAccumT",  #248 (line in Coconut source)
    "accumToStateT",  #249 (line in Coconut source)
    "Accum",  #250 (line in Coconut source)
    "mapAccum",  #251 (line in Coconut source)
    "liftCallCC",  #252 (line in Coconut source)
    "liftCatch",  #253 (line in Coconut source)
    "liftListen",  #254 (line in Coconut source)
    "liftPass"]  #255 (line in Coconut source)
