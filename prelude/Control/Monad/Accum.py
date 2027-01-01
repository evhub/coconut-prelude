#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x44f3c606

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Monad/Accum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Accum: the MonadAccum class (as in Haskell's mtl), whose
accum, look, looks, and add work in AccumT and in any other monad
transformer over it, into which they are lifted automatically.

Instances: a static __accum__(func) method, where func maps the history to a
(result, what to add to it) pair. Transformers without __accum__ lift it
with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import mempty  #14 (line in Coconut source)
from prelude.base.classes import Polymorphic  #14 (line in Coconut source)
from prelude.base.classes import Deferred  #14 (line in Coconut source)
from prelude.base.classes import DeferredBind  #14 (line in Coconut source)
from prelude.base.classes import noInstance  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import Accum  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import runAccum  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import execAccum  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import evalAccum  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import mapAccum  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import AccumT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import runAccumT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import execAccumT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import evalAccumT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import mapAccumT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import readerToAccumT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import writerToAccumT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import accumToStateT  # NOQA (re-exported, as mtl does)  #22 (line in Coconut source)


class MonadAccum(T.Protocol):  #39 (line in Coconut source)
    """
    class (Monoid w, Monad m) => MonadAccum w m | m -> w where
        accum :: (w -> (a, w)) -> m a
    """  #43 (line in Coconut source)
    @staticmethod  #44 (line in Coconut source)
    def __accum__(func: T.Any, /) -> T.Any:  #45 (line in Coconut source)
        ...  #45 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #45 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

class AccumOp(_coconut.collections.namedtuple("AccumOp", ('func',)), Polymorphic):  #48 (line in Coconut source)
    """
    accum(func) before it knows what MonadAccum it's in; resolved using the
    __accum__ method, or lifted with __lift__ (see asTypeOf)
    """  #52 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('func',)  #48 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #48 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #48 (line in Coconut source)
        __iter_getitem__ = None  #48 (line in Coconut source)

    if TYPE_CHECKING:  #54 (line in Coconut source)
        @_coconut_tco  #54 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #54 (line in Coconut source)

            _coconut_case_example_0 = example  #56 (line in Coconut source)
            if (defines)(_coconut_case_example_0, "__accum__"):  #59 (line in Coconut source)
                return method(_coconut_case_example_0, "__accum__")(self.func)  #60 (line in Coconut source)
            _coconut_case_example_1 = _coconut_sentinel  #61 (line in Coconut source)
            if (defines)(_coconut_case_example_1, "__lift__"):  #64 (line in Coconut source)
                return method(_coconut_case_example_1, "__lift__")(self)  #65 (line in Coconut source)
            _coconut_case_example_2 = _coconut_sentinel  #66 (line in Coconut source)
            return noInstance("MonadAccum", _coconut_case_example_2)  #66 (line in Coconut source)

    else:  #54 (line in Coconut source)
        @_coconut_tco  #54 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #54 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #54 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #56 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #56 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #56 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    self = _coconut_match_set_name_self  #56 (line in Coconut source)
                    example = _coconut_match_set_name_example  #56 (line in Coconut source)
                    if (defines)(example, "__accum__"):  #59 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__accum__"))(self.func)  #60 (line in Coconut source)
                    else:  #59 (line in Coconut source)
                        _coconut_match_check_0 = False  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #61 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #61 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #61 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    self = _coconut_match_set_name_self  #61 (line in Coconut source)
                    example = _coconut_match_set_name_example  #61 (line in Coconut source)
                    if (defines)(example, "__lift__"):  #64 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #65 (line in Coconut source)
                    else:  #64 (line in Coconut source)
                        _coconut_match_check_0 = False  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #66 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_4  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    example = _coconut_match_set_name_example  #66 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MonadAccum", example)  #66 (line in Coconut source)


            if _coconut_match_check_0 is False:  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




    @_coconut_tco  #68 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(DeferredBind)(self, func)  #70 (line in Coconut source)


    def __repr__(self) -> str:  #72 (line in Coconut source)
        return "<accum>"  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #72 (line in Coconut source)

def accum(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #75 (line in Coconut source)
    """
    accum :: MonadAccum w m => (w -> (a, w)) -> m a
    """  #78 (line in Coconut source)
    return AccumOp(func)  #79 (line in Coconut source)


# look :: MonadAccum w m => m w
if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #75 (line in Coconut source)


look: T.Any = accum(lambda w: (w, mempty))  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def looks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #86 (line in Coconut source)
    """
    looks :: MonadAccum w m => (w -> a) -> m a
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(accum)(lambda w: (func(w), mempty))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def add(w: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    add :: MonadAccum w m => w -> m ()
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(accum)(lambda _: ((), w))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #93 (line in Coconut source)


__all__ = [  #100 (line in Coconut source)
    "AccumT",  #101 (line in Coconut source)
    "runAccumT",  #102 (line in Coconut source)
    "execAccumT",  #103 (line in Coconut source)
    "evalAccumT",  #104 (line in Coconut source)
    "runAccum",  #105 (line in Coconut source)
    "execAccum",  #106 (line in Coconut source)
    "evalAccum",  #107 (line in Coconut source)
    "AccumOp",  #108 (line in Coconut source)
    "accum",  #109 (line in Coconut source)
    "look",  #110 (line in Coconut source)
    "looks",  #111 (line in Coconut source)
    "add",  #112 (line in Coconut source)
    "MonadAccum",  #113 (line in Coconut source)
    "Accum",  #114 (line in Coconut source)
    "mapAccum",  #115 (line in Coconut source)
    "mapAccumT",  #116 (line in Coconut source)
    "readerToAccumT",  #117 (line in Coconut source)
    "writerToAccumT",  #118 (line in Coconut source)
    "accumToStateT"]  #119 (line in Coconut source)
