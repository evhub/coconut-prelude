#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3b45bc5e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Monad/Reader/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Reader.Class: the MonadReader class (as in Haskell's mtl),
whose ask, asks, reader, and local work in any monad with an environment:
Reader, ReaderT, RWST, plain functions, and any other monad transformer
over one of those (ask is lifted into it automatically, and local runs
the inner computation in the modified environment).

Instances: a static __reader__(func) method, where func maps the
environment to a result, and a __local__(self, func) method. The ones that
a transformer doesn't have are lifted to its inner monad (see
Control.Monad.Trans.Control).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.classes import Generalizable  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import Polymorphic  #17 (line in Coconut source)
from prelude.base.classes import Pure  #17 (line in Coconut source)
from prelude.base.classes import Deferred  #17 (line in Coconut source)
from prelude.base.classes import DeferredBind  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_op  #25 (line in Coconut source)


def _is_function(x: T.Any) -> bool:  #28 (line in Coconut source)
    return callable(x) and not (isinstance)(x, Polymorphic) and not (defines)(x, "__fmap__")  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #28 (line in Coconut source)


class MonadReader(T.Protocol):  #32 (line in Coconut source)
    """
    class Monad m => MonadReader r m | m -> r where
        reader :: (r -> a) -> m a
        local :: (r -> r) -> m a -> m a
    """  #37 (line in Coconut source)
    @staticmethod  #38 (line in Coconut source)
    def __reader__(func: T.Any, /) -> T.Any:  #39 (line in Coconut source)
        ...  #39 (line in Coconut source)


    def __local__(self, func: T.Any, /) -> T.Any:  #41 (line in Coconut source)
        ...  #41 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #41 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)

class ReaderOp(_coconut.collections.namedtuple("ReaderOp", ('func',)), Polymorphic):  #44 (line in Coconut source)
    """
    reader(func) before it knows what MonadReader it's in; resolved using
    the __reader__ method, or lifted with __lift__ (see asTypeOf)
    """  #48 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('func',)  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    if TYPE_CHECKING:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #50 (line in Coconut source)

            _coconut_case_example_0 = example  #52 (line in Coconut source)
            if (defines)(_coconut_case_example_0, "__reader__"):  #54 (line in Coconut source)
                return method(_coconut_case_example_0, "__reader__")(self.func)  #55 (line in Coconut source)
            _coconut_case_example_1 = _coconut_sentinel  #56 (line in Coconut source)
            if (defines)(_coconut_case_example_1, "__lift__"):  #58 (line in Coconut source)
                return method(_coconut_case_example_1, "__lift__")(self)  #59 (line in Coconut source)
            _coconut_case_item_0 = example  #60 (line in Coconut source)
            if _coconut.bool():  #60 (line in Coconut source)
                _coconut_case_example_2 = _coconut_sentinel  #60 (line in Coconut source)
                return self.func  #60 (line in Coconut source)
            _coconut_case_example_3 = _coconut_sentinel  #61 (line in Coconut source)
            raise TypeError(f"no MonadReader instance for {type(_coconut_case_example_3).__name__}")  #62 (line in Coconut source)

    else:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #50 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #52 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #52 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #52 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    self = _coconut_match_set_name_self  #52 (line in Coconut source)
                    example = _coconut_match_set_name_example  #52 (line in Coconut source)
                    if (defines)(example, "__reader__"):  #54 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__reader__"))(self.func)  #55 (line in Coconut source)
                    else:  #54 (line in Coconut source)
                        _coconut_match_check_0 = False  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #56 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #56 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    self = _coconut_match_set_name_self  #56 (line in Coconut source)
                    example = _coconut_match_set_name_example  #56 (line in Coconut source)
                    if (defines)(example, "__lift__"):  #58 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #59 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        _coconut_match_check_0 = False  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #60 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #60 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_4  #60 (line in Coconut source)
                    if (_is_function)(_coconut_match_temp_5):  #60 (line in Coconut source)
                        _coconut_match_set_name_example = _coconut_match_temp_5  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    self = _coconut_match_set_name_self  #60 (line in Coconut source)
                    example = _coconut_match_set_name_example  #60 (line in Coconut source)

                    return self.func  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #61 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_6  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    example = _coconut_match_set_name_example  #61 (line in Coconut source)

                    raise TypeError(f"no MonadReader instance for {type(example).__name__}")  #62 (line in Coconut source)


            if _coconut_match_check_0 is False:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




    @_coconut_tco  #64 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #64 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #66 (line in Coconut source)
        return _coconut_tail_call_of(DeferredBind)(self, func)  #66 (line in Coconut source)


    def __repr__(self) -> str:  #68 (line in Coconut source)
        return "<reader>"  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #68 (line in Coconut source)

def reader(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderOp:  #71 (line in Coconut source)
    """
    reader :: MonadReader r m => (r -> a) -> m a
    """  #74 (line in Coconut source)
    return ReaderOp(func)  #75 (line in Coconut source)


# ask :: MonadReader r m => m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #71 (line in Coconut source)


ask: ReaderOp = reader(ident)  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)

asks = reader  #81 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #84 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #84 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Pure, _coconut.typing.cast(Pure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #91 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #91 (line in Coconut source)
            _coconut_case_m_0 = m  #91 (line in Coconut source)
            return _coconut_case_m_0  #91 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #92 (line in Coconut source)
            _coconut_case_m_1 = m  #92 (line in Coconut source)
            return Deferred(_coconut_case_m_1, _coconut_partial(local, func))  #92 (line in Coconut source)
        _coconut_case_m_2 = m  #93 (line in Coconut source)
        if (defines)(_coconut_case_m_2, "__local__"):  #93 (line in Coconut source)
            return method(_coconut_case_m_2, "__local__")(func)  #93 (line in Coconut source)
        _coconut_case_m_3 = _coconut_sentinel  #94 (line in Coconut source)
        if (defines)(_coconut_case_m_3, "__controlT__"):  #94 (line in Coconut source)
            return _lift_op(_coconut_case_m_3, _coconut_partial(local, func), _coconut_case_m_3)  #94 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #95 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #95 (line in Coconut source)
            return local(func, _coconut_case_m_4.generalize())  #95 (line in Coconut source)
        _coconut_case_item_1 = m  #96 (line in Coconut source)
        if _coconut.bool():  #96 (line in Coconut source)
            _coconut_case_m_5 = _coconut_sentinel  #96 (line in Coconut source)
            return _coconut_base_compose(func, (_coconut_case_m_5, 0, False))  #96 (line in Coconut source)
        _coconut_case_m_6 = _coconut_sentinel  #97 (line in Coconut source)
        raise TypeError(f"no MonadReader instance for {type(_coconut_case_m_6).__name__}")  #98 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('0 func, m', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "m": 'T.Any', "return": 'T.Any'})  #84 (line in Coconut source)
    def local(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #84 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #84 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #84 (line in Coconut source)
        while True:  #84 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #84 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
            if not _coconut_match_check_1:  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #91 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Pure):  #91 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_7  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_1 = True  #91 (line in Coconut source)
                if _coconut_match_check_1:  #91 (line in Coconut source)
                    m = _coconut_match_set_name_m  #91 (line in Coconut source)

                    return m  #91 (line in Coconut source)

            if not _coconut_match_check_1:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #92 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #92 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_8  #92 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, Polymorphic):  #92 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_9  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_1 = True  #92 (line in Coconut source)
                if _coconut_match_check_1:  #92 (line in Coconut source)
                    func = _coconut_match_set_name_func  #92 (line in Coconut source)
                    m = _coconut_match_set_name_m  #92 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_partial(local, func))  #92 (line in Coconut source)

            if not _coconut_match_check_1:  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #93 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #93 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10  #93 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
                if _coconut_match_check_1:  #93 (line in Coconut source)
                    func = _coconut_match_set_name_func  #93 (line in Coconut source)
                    m = _coconut_match_set_name_m  #93 (line in Coconut source)
                    if (defines)(m, "__local__"):  #93 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__local__"))(func)  #93 (line in Coconut source)
                    else:  #93 (line in Coconut source)
                        _coconut_match_check_1 = False  #93 (line in Coconut source)

            if not _coconut_match_check_1:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #94 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #94 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_12  #94 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_13  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    func = _coconut_match_set_name_func  #94 (line in Coconut source)
                    m = _coconut_match_set_name_m  #94 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #94 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_op)(m, _coconut_partial(local, func), m)  #94 (line in Coconut source)
                    else:  #94 (line in Coconut source)
                        _coconut_match_check_1 = False  #94 (line in Coconut source)

            if not _coconut_match_check_1:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #95 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #95 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_14  #95 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, Generalizable):  #95 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_15  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    func = _coconut_match_set_name_func  #95 (line in Coconut source)
                    m = _coconut_match_set_name_m  #95 (line in Coconut source)

                    try:  #95 (line in Coconut source)
                        _coconut_tre_check_0 = local is _coconut_recursive_func_0  #95 (line in Coconut source)
                    except _coconut.NameError:  #95 (line in Coconut source)
                        _coconut_tre_check_0 = False  #95 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #95 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, m.generalize())  #95 (line in Coconut source)
                        continue  #95 (line in Coconut source)
                    else:  #95 (line in Coconut source)
                        return _coconut_tail_call_of(local)(func, m.generalize())  #95 (line in Coconut source)


            if not _coconut_match_check_1:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #96 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #96 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_16  #96 (line in Coconut source)
                    if (_is_function)(_coconut_match_temp_17):  #96 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_17  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    func = _coconut_match_set_name_func  #96 (line in Coconut source)
                    m = _coconut_match_set_name_m  #96 (line in Coconut source)

                    return _coconut_base_compose(func, (m, 0, False))  #96 (line in Coconut source)

            if not _coconut_match_check_1:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #97 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_18  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_match_check_1:  #97 (line in Coconut source)
                    m = _coconut_match_set_name_m  #97 (line in Coconut source)

                    raise TypeError(f"no MonadReader instance for {type(m).__name__}")  #98 (line in Coconut source)



            if _coconut_match_check_1 is False:  #84 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def local', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
            return None  #84 (line in Coconut source)

    _coconut_recursive_func_0 = local  #84 (line in Coconut source)



__all__ = [  #101 (line in Coconut source)
    "ReaderOp",  #102 (line in Coconut source)
    "reader",  #103 (line in Coconut source)
    "ask",  #104 (line in Coconut source)
    "asks",  #105 (line in Coconut source)
    "local",  #106 (line in Coconut source)
    "MonadReader"]  #107 (line in Coconut source)
