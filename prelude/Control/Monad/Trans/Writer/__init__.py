#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x24195aa1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/Writer/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Writer: the WriterT monad transformer, which adds an
accumulated Monoid output to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #22 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_WriterT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('action',)  #25 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'WriterT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def action(self) -> 'T.Any':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_WriterT(_coconut.NamedTuple("WriterT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class WriterT(_coconut_data_fields_WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    newtype WriterT w m a = WriterT {runWriterT :: m (a, w)}
    -- WriterT(m) wraps an inner monadic (result, output) pair; binds are
    --  run by a loop, so long chains of binds run in constant stack space
    --  when the inner monad is pure or stack-safe itself
    """  #31 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('action',)  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        action: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)

    @staticmethod  #32 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> WriterT[T.Any, T.Any, _coconut_typevar_B_0]:  #33 (line in Coconut source)
        return WriterT(pure((x, mempty)))  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __fmap__(self,  #35 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #35 (line in Coconut source)
            lambda a: WriterT(pure((func(a), mempty))))  #36 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> WriterT[_coconut_typevar_W_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #39 (line in Coconut source)
        return WriterT(Bind(self, func))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __fail__(msg: str) -> WriterT:  #45 (line in Coconut source)
        from prelude.base.classes import fail  #46 (line in Coconut source)
        return WriterT(fail(msg))  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __lift__(m: T.Any) -> WriterT:  #50 (line in Coconut source)
        return WriterT(fmap(lambda a: (a, mempty), m))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WriterT:  #53 (line in Coconut source)
        return _coconut_tail_call_of(WriterT.__lift__)(liftIO(io))  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __writer__(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterT:  #56 (line in Coconut source)
        return WriterT(pure(aw))  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __listen__(self) -> WriterT:  #58 (line in Coconut source)
        return _coconut_tail_call_of(listen)(self)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __pass__(self) -> WriterT:  #60 (line in Coconut source)
        return _coconut_tail_call_of(pass_)(self)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    def __controlT__(func: T.Any) -> WriterT:  #63 (line in Coconut source)
        return WriterT(func(runWriterT))  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #66 (line in Coconut source)


    def __repr__(self) -> str:  #68 (line in Coconut source)
        return "<WriterT>"  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #68 (line in Coconut source)

_nullWriterT: WriterT = WriterT(pure((None, mempty)))  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def asWriterT(m: T.Any) -> WriterT:  #74 (line in Coconut source)
    """
    asWriterT :: WriterT w m a -> WriterT w m a
    -- resolves placeholders like pure(x) and lift(m) to WriterT
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullWriterT)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterT)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _run(m: WriterT, acc: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #82 (line in Coconut source)
    while True:  #82 (line in Coconut source)
        _coconut_match_to_0 = m.action  #83 (line in Coconut source)
        _coconut_match_check_0 = False  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #83 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #83 (line in Coconut source)
            inner = _coconut.unmatched  #83 (line in Coconut source)
            cont = _coconut.unmatched  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #83 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #83 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #83 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #83 (line in Coconut source)
                _coconut_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_match_check_0:  #83 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #83 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #83 (line in Coconut source)
        if _coconut_match_check_0:  #83 (line in Coconut source)
            try:  #84 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #84 (line in Coconut source)
            except _coconut.NameError:  #84 (line in Coconut source)
                _coconut_tre_check_0 = False  #84 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #84 (line in Coconut source)
                (m, acc, conts,) = (asWriterT(inner), acc, (cont, conts),)  #84 (line in Coconut source)
                continue  #84 (line in Coconut source)
            else:  #84 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asWriterT(inner), acc, (cont, conts))  #84 (line in Coconut source)

        elif TYPE_CHECKING:  #84 (line in Coconut source)
            assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #84 (line in Coconut source)
        result = m.action  #85 (line in Coconut source)
        if not conts:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #87 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
                    if TYPE_CHECKING:  #87 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut.unmatched  #87 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut.unmatched  #87 (line in Coconut source)
                        a = _coconut.unmatched  #87 (line in Coconut source)
                        w = _coconut.unmatched  #87 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #87 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #87 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #87 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_1[1]  #87 (line in Coconut source)
                    if _coconut_match_kwargs:  #87 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
                    a = _coconut_match_set_name_a  #87 (line in Coconut source)
                    w = _coconut_match_set_name_w  #87 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #87 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
                    return (a, mappend(acc, w))  #87 (line in Coconut source)

            return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, mappend(acc, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), result)  #87 (line in Coconut source)
        next_cont, rest = conts  #88 (line in Coconut source)
        _coconut_match_to_1 = result  #89 (line in Coconut source)
        _coconut_match_check_1 = False  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #89 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #89 (line in Coconut source)
            a = _coconut.unmatched  #89 (line in Coconut source)
            w = _coconut.unmatched  #89 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #89 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #89 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #89 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_3[0]  #89 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_3[1]  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
        if _coconut_match_check_1:  #89 (line in Coconut source)
            a = _coconut_match_set_name_a  #89 (line in Coconut source)
            w = _coconut_match_set_name_w  #89 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #89 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
        if _coconut_match_check_1:  #89 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asWriterT(next_cont(a)), mappend(acc, w), rest)  #90 (line in Coconut source)
        @_coconut_tco  #91 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #91 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_set_name_a2 = _coconut.unmatched  #91 (line in Coconut source)
                _coconut_match_set_name_w2 = _coconut.unmatched  #91 (line in Coconut source)
                a2 = _coconut.unmatched  #92 (line in Coconut source)
                w2 = _coconut.unmatched  #92 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a2, w2))', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #91 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a2, w2))', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)
            _coconut_match_set_name_a2 = _coconut_match_temp_4[0]  #91 (line in Coconut source)
            _coconut_match_set_name_w2 = _coconut_match_temp_4[1]  #91 (line in Coconut source)
            if _coconut_match_kwargs:  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a2, w2))', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)
            a2 = _coconut_match_set_name_a2  #91 (line in Coconut source)
            w2 = _coconut_match_set_name_w2  #91 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #91 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a2, w2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asWriterT(next_cont(a2)), mappend(acc, w2), rest)  #92 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_1))  #91 (line in Coconut source)
        return None  #82 (line in Coconut source)


_coconut_recursive_func_0 = _run  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #82 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def runWriterT(m: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    runWriterT :: WriterT w m a -> m (a, w)
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asWriterT(m), mempty, ())  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterT)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def execWriterT(m: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    execWriterT :: Monad m => WriterT w m a -> m w
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runWriterT(m))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterT)  #103 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #110 (line in Coconut source)

def writer(aw: (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_W_1])) -> WriterT[_coconut_typevar_W_1, T.Any, _coconut_typevar_A_1]:  #110 (line in Coconut source)
    """
    writer :: Monad m => (a, w) -> WriterT w m a
    """  #113 (line in Coconut source)
    return WriterT(pure(aw))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #110 (line in Coconut source)


_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #117 (line in Coconut source)

def tell(w: _coconut_typevar_W_2) -> WriterT[_coconut_typevar_W_2, T.Any, Unit]:  #117 (line in Coconut source)
    """
    tell :: Monad m => w -> WriterT w m ()
    """  #120 (line in Coconut source)
    return WriterT(pure(((), w)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #117 (line in Coconut source)


def listen(m: T.Any) -> WriterT:  #124 (line in Coconut source)
    """
    listen :: Monad m => WriterT w m a -> WriterT w m (a, w)
    """  #127 (line in Coconut source)
    if TYPE_CHECKING:  #128 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #128 (line in Coconut source)
    else:  #128 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #128 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #128 (line in Coconut source)
                a = _coconut.unmatched  #128 (line in Coconut source)
                w = _coconut.unmatched  #128 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #128 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_5[0]  #128 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_5[1]  #128 (line in Coconut source)
            if _coconut_match_kwargs:  #128 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
            a = _coconut_match_set_name_a  #128 (line in Coconut source)
            w = _coconut_match_set_name_w  #128 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #128 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
            return ((a, w), w)  #128 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), runWriterT(m)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #124 (line in Coconut source)


def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #131 (line in Coconut source)
    """
    listens :: Monad m => (w -> b) -> WriterT w m a -> WriterT w m (a, b)
    """  #134 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(((a, func(w)), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #135 (line in Coconut source)
    else:  #135 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #135 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #135 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #135 (line in Coconut source)
                a = _coconut.unmatched  #135 (line in Coconut source)
                w = _coconut.unmatched  #135 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #135 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_6[0]  #135 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_6[1]  #135 (line in Coconut source)
            if _coconut_match_kwargs:  #135 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
            a = _coconut_match_set_name_a  #135 (line in Coconut source)
            w = _coconut_match_set_name_w  #135 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #135 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
            return ((a, func(w)), w)  #135 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([(((a, func(w)), w)) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), runWriterT(m)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #131 (line in Coconut source)


def pass_(m: T.Any) -> WriterT:  #138 (line in Coconut source)
    """
    pass :: Monad m => WriterT w m (a, w -> w) -> WriterT w m a
    -- m returns a result and a function, which is applied to m's output
    """  #142 (line in Coconut source)
    if TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, func] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #143 (line in Coconut source)
    else:  #143 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #143 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #143 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #143 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #143 (line in Coconut source)
                a = _coconut.unmatched  #143 (line in Coconut source)
                func = _coconut.unmatched  #143 (line in Coconut source)
                w = _coconut.unmatched  #143 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((a, func), w))', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #143 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((a, func), w))', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #143 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_7[1]  #143 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((a, func), w))', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_8[0]  #143 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_8[1]  #143 (line in Coconut source)
            if _coconut_match_kwargs:  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((a, func), w))', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            a = _coconut_match_set_name_a  #143 (line in Coconut source)
            func = _coconut_match_set_name_func  #143 (line in Coconut source)
            w = _coconut_match_set_name_w  #143 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #143 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((a, func), w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
            return (a, func(w))  #143 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [a, func] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), runWriterT(m)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #138 (line in Coconut source)


def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #146 (line in Coconut source)
    """
    censor :: Monad m => (w -> w) -> WriterT w m a -> WriterT w m a
    """  #149 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #150 (line in Coconut source)
    else:  #150 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #150 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #150 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #150 (line in Coconut source)
                a = _coconut.unmatched  #150 (line in Coconut source)
                w = _coconut.unmatched  #150 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #150 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_9[0]  #150 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_9[1]  #150 (line in Coconut source)
            if _coconut_match_kwargs:  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, w))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            a = _coconut_match_set_name_a  #150 (line in Coconut source)
            w = _coconut_match_set_name_w  #150 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
            return (a, func(w))  #150 (line in Coconut source)

    return WriterT(fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), runWriterT(m)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #146 (line in Coconut source)


def mapWriterT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> WriterT:  #153 (line in Coconut source)
    """
    mapWriterT :: (m (a, w) -> n (b, w')) -> WriterT w m a -> WriterT w' n b
    """  #156 (line in Coconut source)
    return WriterT(func(runWriterT(m)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriterT)  #153 (line in Coconut source)


def writerT(m: T.Any) -> WriterT:  #160 (line in Coconut source)
    """
    writerT :: Functor m => m (a, w) -> WriterT w m a
    """  #163 (line in Coconut source)
    return WriterT(m)  #164 (line in Coconut source)


# Writer w = WriterT w Identity (Control.Monad.Writer has a faster Writer type):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerT)  #160 (line in Coconut source)


Writer = WriterT  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def runWriter(m: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #172 (line in Coconut source)
    """
    runWriter :: Writer w a -> (a, w)
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runWriterT(m))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriter)  #172 (line in Coconut source)


def execWriter(m: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    execWriter :: Writer w a -> w
    """  #182 (line in Coconut source)
    return runWriter(m)[1]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriter)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def mapWriter(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> WriterT:  #186 (line in Coconut source)
    """
    mapWriter :: ((a, w) -> (b, w')) -> Writer w a -> Writer w' b
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(mapWriterT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #190 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (WriterT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWriter)  #186 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, WriterT)  #197 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (WriterT m) a
liftCatch = _coconut_partial(_lift_catch, WriterT)  #200 (line in Coconut source)


__all__ = [  #203 (line in Coconut source)
    "WriterT",  #204 (line in Coconut source)
    "asWriterT",  #205 (line in Coconut source)
    "runWriterT",  #206 (line in Coconut source)
    "execWriterT",  #207 (line in Coconut source)
    "writer",  #208 (line in Coconut source)
    "tell",  #209 (line in Coconut source)
    "listen",  #210 (line in Coconut source)
    "censor",  #211 (line in Coconut source)
    "mapWriterT",  #212 (line in Coconut source)
    "listens",  #213 (line in Coconut source)
    "pass_",  #214 (line in Coconut source)
    "writerT",  #215 (line in Coconut source)
    "Writer",  #216 (line in Coconut source)
    "runWriter",  #217 (line in Coconut source)
    "execWriter",  #218 (line in Coconut source)
    "mapWriter",  #219 (line in Coconut source)
    "liftCallCC",  #220 (line in Coconut source)
    "liftCatch"]  #221 (line in Coconut source)
