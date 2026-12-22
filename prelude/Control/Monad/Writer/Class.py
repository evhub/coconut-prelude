#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x256b3b28

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../prelude-source/Control/Monad/Writer/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Writer.Class: the MonadWriter class (as in Haskell's mtl),
whose writer, tell, listen, listens, pass_, and censor work in any monad
with an output: Writer, WriterT, RWST, and any other monad transformer over
one of those (tell is lifted into it automatically, and listen and pass_
reach the inner output).

Instances: a static __writer__(aw) method, where aw is a (result, output)
pair, and __listen__(self) and __pass__(self) methods. Transformers
without __writer__ lift it with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import Polymorphic  #16 (line in Coconut source)
from prelude.base.classes import Pure  #16 (line in Coconut source)
from prelude.base.classes import Deferred  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)


class WriterOp(_coconut.collections.namedtuple("WriterOp", ('aw',)), Polymorphic):  #19 (line in Coconut source)
    """
    writer(aw) before it knows what MonadWriter it's in; resolved using the
    __writer__ method, or lifted with __lift__ (see asTypeOf)
    """  #23 (line in Coconut source)

    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('aw',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (aw,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    if TYPE_CHECKING:  #25 (line in Coconut source)
        @_coconut_tco  #25 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #25 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        @_coconut_tco  #25 (line in Coconut source)
        @_coconut_mark_as_match  #26 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #25 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #25 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #25 (line in Coconut source)
            if TYPE_CHECKING:  #25 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #25 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #27 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #27 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #27 (line in Coconut source)
                if TYPE_CHECKING:  #27 (line in Coconut source)
                    self = _coconut_sentinel  #27 (line in Coconut source)
                    example = _coconut_sentinel  #27 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #27 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #27 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #27 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #27 (line in Coconut source)
                    if not _coconut_match_kwargs:  #27 (line in Coconut source)
                        _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #27 (line in Coconut source)
                        self = _coconut_match_set_name_self  #27 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #27 (line in Coconut source)
                        example = _coconut_match_set_name_example  #27 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__writer__")):  #27 (line in Coconut source)
                    _coconut_match_check_0 = False  #27 (line in Coconut source)

                if _coconut_match_check_0:  #27 (line in Coconut source)

                        if TYPE_CHECKING:  #27 (line in Coconut source)
                            assert (defines)(example, "__writer__")  #27 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__writer__"))(self.aw)  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #28 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #28 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #28 (line in Coconut source)
                if TYPE_CHECKING:  #28 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #28 (line in Coconut source)
                    self = _coconut_sentinel  #28 (line in Coconut source)
                    example = _coconut_sentinel  #28 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #28 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #28 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #28 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #28 (line in Coconut source)
                        self = _coconut_match_set_name_self  #28 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #28 (line in Coconut source)
                        example = _coconut_match_set_name_example  #28 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__lift__")):  #28 (line in Coconut source)
                    _coconut_match_check_0 = False  #28 (line in Coconut source)

                if _coconut_match_check_0:  #28 (line in Coconut source)

                        if TYPE_CHECKING:  #28 (line in Coconut source)
                            assert (defines)(example, "__lift__")  #28 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #29 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #29 (line in Coconut source)
                if TYPE_CHECKING:  #29 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #29 (line in Coconut source)
                    example = _coconut_sentinel  #29 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #29 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_4  #29 (line in Coconut source)
                    if not _coconut_match_kwargs:  #29 (line in Coconut source)
                        _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #29 (line in Coconut source)
                        example = _coconut_match_set_name_example  #29 (line in Coconut source)

                if _coconut_match_check_0:  #29 (line in Coconut source)

                        raise TypeError("no MonadWriter instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #30 (line in Coconut source)


            if _coconut_match_check_0 is False:  #25 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args)  #25 (line in Coconut source)




    @_coconut_tco  #32 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #32 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #34 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #34 (line in Coconut source)


    def __repr__(self) -> str:  #36 (line in Coconut source)
        return "<writer>"  #36 (line in Coconut source)



@_coconut_tco  #39 (line in Coconut source)
def writer(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterOp:  #39 (line in Coconut source)
    """
    writer :: MonadWriter w m => (a, w) -> m a
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(WriterOp)(aw)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def tell(w: T.Any) -> WriterOp:  #46 (line in Coconut source)
    """
    tell :: MonadWriter w m => w -> m ()
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(writer)(((), w))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #46 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def listen(m: T.Any) -> T.Any:  #53 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #53 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_mark_as_match  #58 (line in Coconut source)
    def listen(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #53 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_temp_7 = False  # type: _coconut.bool  #60 (line in Coconut source)
                a = _coconut_sentinel  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_8 = Pure  #60 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, _coconut_match_temp_8)):  #60 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                _coconut_match_check_1 = False  #60 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
                    if _coconut_match_temp_6:  #60 (line in Coconut source)
                        if TYPE_CHECKING:  #60 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_5  #60 (line in Coconut source)
                        else:  #60 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_match_temp_5, _coconut_all_fields)  #60 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_9) >= 1:  #60 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_9[0]  #60 (line in Coconut source)
                            _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_5, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #60 (line in Coconut source)
                            if _coconut_match_temp_10:  #60 (line in Coconut source)
                                _coconut_match_check_1 = True  #60 (line in Coconut source)
                    if _coconut_match_check_1:  #60 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                            a = _coconut_match_set_name_a  #60 (line in Coconut source)

                if not _coconut_match_check_1:  #60 (line in Coconut source)
                    if not _coconut_match_temp_6:  #60 (line in Coconut source)
                        if TYPE_CHECKING:  #60 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_5, Pure)  #60 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_self_match(Pure, _coconut_match_temp_5)  #60 (line in Coconut source)
                        else:  #60 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_self_match(Pure, _coconut_match_temp_5)  #60 (line in Coconut source)
                        _coconut_match_check_1 = True  #60 (line in Coconut source)
                    if _coconut_match_check_1:  #60 (line in Coconut source)
                        _coconut_match_check_1 = False  #60 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #60 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
                            if _coconut_match_temp_7:  #60 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_5  #60 (line in Coconut source)
                                _coconut_match_check_1 = True  #60 (line in Coconut source)
                            if _coconut_match_check_1:  #60 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #60 (line in Coconut source)

                        if not _coconut_match_check_1:  #60 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
                            if not _coconut_match_temp_7:  #60 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #60 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_11) is not _coconut.tuple:  #60 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #60 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_11) < 1:  #60 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_11),))  #60 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_5, _coconut_match_temp_11[0], _coconut_sentinel)  #60 (line in Coconut source)
                                if _coconut_match_temp_12 is not _coconut_sentinel:  #60 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_12  #60 (line in Coconut source)
                                    _coconut_match_check_1 = True  #60 (line in Coconut source)
                            if _coconut_match_check_1:  #60 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #60 (line in Coconut source)





            if _coconut_match_check_1:  #60 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)((a, mempty))  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], WriterOp)):  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_sentinel  #61 (line in Coconut source)
                    x = _coconut_sentinel  #61 (line in Coconut source)
                    out = _coconut_sentinel  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #61 (line in Coconut source)
                    _coconut_match_temp_15 = WriterOp  #61 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, _coconut_match_temp_15)):  #61 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_1 = True  #61 (line in Coconut source)
                _coconut_match_temp_16 = False  #61 (line in Coconut source)
                _coconut_match_temp_17 = False  #61 (line in Coconut source)
                if _coconut_match_check_1:  #61 (line in Coconut source)
                    _coconut_match_check_1 = False  #61 (line in Coconut source)
                    if not _coconut_match_check_1:  #61 (line in Coconut source)
                        _coconut_match_temp_18 = False  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #61 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_sentinel  #61 (line in Coconut source)
                        if _coconut_match_temp_14:  #61 (line in Coconut source)
                            if TYPE_CHECKING:  #61 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_13, WriterOp)  #61 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_13  #61 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19  #61 (line in Coconut source)
                            else:  #61 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_13  #61 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_tuple_getitem(_coconut_match_temp_19, _coconut_all_fields)  #61 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_20) >= 1:  #61 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_20[0]  #61 (line in Coconut source)
                                _coconut_match_temp_22 = (_coconut.len(_coconut_match_temp_20) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_20) <= _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {}) and _coconut_match_temp_20[i] == _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_19, "__match_args__") else _coconut.len(_coconut_match_temp_20) == 1  #61 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_21, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut_match_temp_22):  #61 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)  #61 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #61 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_21[1]  #61 (line in Coconut source)
                                    _coconut_match_check_1 = True  #61 (line in Coconut source)
                        if _coconut_match_check_1:  #61 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #61 (line in Coconut source)
                                x = _coconut_match_set_name_x  #61 (line in Coconut source)
                            if _coconut_match_set_name_out is not _coconut_sentinel:  #61 (line in Coconut source)
                                out = _coconut_match_set_name_out  #61 (line in Coconut source)
                        if _coconut_match_check_1 and (_coconut_match_temp_18):  #61 (line in Coconut source)
                            _coconut_match_temp_16 = True  #61 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #61 (line in Coconut source)
                        if not _coconut_match_temp_14:  #61 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_self_match(WriterOp, _coconut_match_temp_13)  #61 (line in Coconut source)
                            _coconut_match_check_1 = True  #61 (line in Coconut source)
                        _coconut_match_temp_24 = False  #61 (line in Coconut source)
                        _coconut_match_temp_25 = False  #61 (line in Coconut source)
                        if _coconut_match_check_1:  #61 (line in Coconut source)
                            _coconut_match_check_1 = False  #61 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #61 (line in Coconut source)
                                _coconut_match_temp_26 = False  #61 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #61 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #61 (line in Coconut source)
                                if (_coconut_match_temp_23) and ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #61 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #61 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_13[0]  #61 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_13[1]  #61 (line in Coconut source)
                                    _coconut_match_check_1 = True  #61 (line in Coconut source)
                                if _coconut_match_check_1:  #61 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #61 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #61 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #61 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #61 (line in Coconut source)
                                if _coconut_match_check_1 and (_coconut_match_temp_26):  #61 (line in Coconut source)
                                    _coconut_match_temp_24 = True  #61 (line in Coconut source)

                            if not _coconut_match_check_1:  #61 (line in Coconut source)
                                _coconut_match_temp_27 = False  #61 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #61 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #61 (line in Coconut source)
                                if not _coconut_match_temp_23:  #61 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut.getattr(WriterOp, '__match_args__', ())  # type: _coconut.typing.Any  #61 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_28) is not _coconut.tuple:  #61 (line in Coconut source)
                                        raise _coconut.TypeError("WriterOp.__match_args__ must be a tuple")  #61 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_28) < 1:  #61 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'WriterOp' only supports %s)" % (_coconut.len(_coconut_match_temp_28),))  #61 (line in Coconut source)
                                    _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_13, _coconut_match_temp_28[0], _coconut_sentinel)  #61 (line in Coconut source)
                                    if (_coconut_match_temp_29 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_29, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #61 (line in Coconut source)
                                        _coconut_match_temp_27 = _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)  #61 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #61 (line in Coconut source)
                                        _coconut_match_set_name_out = _coconut_match_temp_29[1]  #61 (line in Coconut source)
                                        _coconut_match_check_1 = True  #61 (line in Coconut source)
                                if _coconut_match_check_1:  #61 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #61 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #61 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #61 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #61 (line in Coconut source)
                                if _coconut_match_check_1 and (_coconut_match_temp_27):  #61 (line in Coconut source)
                                    _coconut_match_temp_25 = True  #61 (line in Coconut source)


                        if _coconut_match_check_1 and (_coconut_match_temp_24 or _coconut_match_temp_25):  #61 (line in Coconut source)
                            _coconut_match_temp_17 = True  #61 (line in Coconut source)


                if _coconut_match_check_1 and (_coconut_match_temp_16 or _coconut_match_temp_17):  #61 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def listen:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)

            if _coconut_match_check_1:  #61 (line in Coconut source)

                    return _coconut_tail_call_of(WriterOp)(((x, out), out))  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #62 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                m = _coconut_sentinel  #62 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #62 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, Polymorphic):  #62 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_30  #62 (line in Coconut source)
                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                        _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #62 (line in Coconut source)
                    m = _coconut_match_set_name_m  #62 (line in Coconut source)

            if _coconut_match_check_1:  #62 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, listen)  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #63 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                m = _coconut_sentinel  #63 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #63 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_31  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #63 (line in Coconut source)
                    m = _coconut_match_set_name_m  #63 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(m, "__listen__")):  #63 (line in Coconut source)
                _coconut_match_check_1 = False  #63 (line in Coconut source)

            if _coconut_match_check_1:  #63 (line in Coconut source)

                    if TYPE_CHECKING:  #63 (line in Coconut source)
                        assert (defines)(m, "__listen__")  #63 (line in Coconut source)
                    return _coconut_tail_call_of(method(m, "__listen__"))()  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                m = _coconut_sentinel  #64 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #64 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_32  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #64 (line in Coconut source)
                    m = _coconut_match_set_name_m  #64 (line in Coconut source)

            if _coconut_match_check_1:  #64 (line in Coconut source)

                    raise TypeError("no MonadWriter instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #65 (line in Coconut source)



        if _coconut_match_check_1 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def listen:', _coconut_match_args)  #53 (line in Coconut source)




if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def pass_(m: T.Any) -> T.Any:  #68 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #68 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_mark_as_match  #73 (line in Coconut source)
    def pass_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #68 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #68 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #68 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #68 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_2:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_temp_35 = False  # type: _coconut.bool  #75 (line in Coconut source)
                a = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_36 = Pure  #75 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_33, _coconut_match_temp_36)):  #75 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_36, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_36)  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_2 = True  #75 (line in Coconut source)
            _coconut_match_temp_37 = False  #75 (line in Coconut source)
            _coconut_match_temp_38 = False  #75 (line in Coconut source)
            if _coconut_match_check_2:  #75 (line in Coconut source)
                _coconut_match_check_2 = False  #75 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #75 (line in Coconut source)
                    _coconut_match_temp_39 = False  #75 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                    if _coconut_match_temp_34:  #75 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_33  #75 (line in Coconut source)
                        if TYPE_CHECKING:  #75 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40  #75 (line in Coconut source)
                        else:  #75 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_tuple_getitem(_coconut_match_temp_40, _coconut_all_fields)  #75 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_41) >= 1:  #75 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41[0]  #75 (line in Coconut source)
                            _coconut_match_temp_43 = (_coconut.len(_coconut_match_temp_41) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_40, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_41) <= _coconut.len(_coconut.getattr(_coconut_match_temp_40, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_40, "_coconut_data_defaults", {}) and _coconut_match_temp_41[i] == _coconut.getattr(_coconut_match_temp_40, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_40, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_40, "__match_args__") else _coconut.len(_coconut_match_temp_41) == 1  #75 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_42, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2) and (_coconut_match_temp_43):  #75 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)  #75 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_42[0]  #75 (line in Coconut source)
                                _coconut_match_check_2 = True  #75 (line in Coconut source)
                    if _coconut_match_check_2:  #75 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #75 (line in Coconut source)
                            a = _coconut_match_set_name_a  #75 (line in Coconut source)
                    if _coconut_match_check_2 and (_coconut_match_temp_39):  #75 (line in Coconut source)
                        _coconut_match_temp_37 = True  #75 (line in Coconut source)

                if not _coconut_match_check_2:  #75 (line in Coconut source)
                    if not _coconut_match_temp_34:  #75 (line in Coconut source)
                        if TYPE_CHECKING:  #75 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_33, Pure)  #75 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_self_match(Pure, _coconut_match_temp_33)  #75 (line in Coconut source)
                        else:  #75 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_self_match(Pure, _coconut_match_temp_33)  #75 (line in Coconut source)
                        _coconut_match_check_2 = True  #75 (line in Coconut source)
                    _coconut_match_temp_44 = False  #75 (line in Coconut source)
                    _coconut_match_temp_45 = False  #75 (line in Coconut source)
                    if _coconut_match_check_2:  #75 (line in Coconut source)
                        _coconut_match_check_2 = False  #75 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #75 (line in Coconut source)
                            _coconut_match_temp_46 = False  #75 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                            if (_coconut_match_temp_35) and ((_coconut.isinstance(_coconut_match_temp_33, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #75 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)  #75 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_33[0]  #75 (line in Coconut source)
                                _coconut_match_check_2 = True  #75 (line in Coconut source)
                            if _coconut_match_check_2:  #75 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #75 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #75 (line in Coconut source)
                            if _coconut_match_check_2 and (_coconut_match_temp_46):  #75 (line in Coconut source)
                                _coconut_match_temp_44 = True  #75 (line in Coconut source)

                        if not _coconut_match_check_2:  #75 (line in Coconut source)
                            _coconut_match_temp_47 = False  #75 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                            if not _coconut_match_temp_35:  #75 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #75 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_48) is not _coconut.tuple:  #75 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #75 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_48) < 1:  #75 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #75 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_33, _coconut_match_temp_48[0], _coconut_sentinel)  #75 (line in Coconut source)
                                if (_coconut_match_temp_49 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_49, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #75 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)  #75 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_49[0]  #75 (line in Coconut source)
                                    _coconut_match_check_2 = True  #75 (line in Coconut source)
                            if _coconut_match_check_2:  #75 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #75 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #75 (line in Coconut source)
                            if _coconut_match_check_2 and (_coconut_match_temp_47):  #75 (line in Coconut source)
                                _coconut_match_temp_45 = True  #75 (line in Coconut source)


                    if _coconut_match_check_2 and (_coconut_match_temp_44 or _coconut_match_temp_45):  #75 (line in Coconut source)
                        _coconut_match_temp_38 = True  #75 (line in Coconut source)


            if _coconut_match_check_2 and (_coconut_match_temp_37 or _coconut_match_temp_38):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pass_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)

            if _coconut_match_check_2:  #75 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)(a)  #75 (line in Coconut source)

        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], WriterOp)):  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_sentinel  #76 (line in Coconut source)
                    x = _coconut_sentinel  #76 (line in Coconut source)
                    func = _coconut_sentinel  #76 (line in Coconut source)
                    out = _coconut_sentinel  #76 (line in Coconut source)
                if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_52 = WriterOp  #76 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_50, _coconut_match_temp_52)):  #76 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_52, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_52)  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                _coconut_match_temp_53 = False  #76 (line in Coconut source)
                _coconut_match_temp_54 = False  #76 (line in Coconut source)
                if _coconut_match_check_2:  #76 (line in Coconut source)
                    _coconut_match_check_2 = False  #76 (line in Coconut source)
                    if not _coconut_match_check_2:  #76 (line in Coconut source)
                        _coconut_match_temp_55 = False  #76 (line in Coconut source)
                        _coconut_match_temp_56 = False  #76 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #76 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_sentinel  #76 (line in Coconut source)
                        if _coconut_match_temp_51:  #76 (line in Coconut source)
                            if TYPE_CHECKING:  #76 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_50, WriterOp)  #76 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_temp_50  #76 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut_match_temp_57  #76 (line in Coconut source)
                            else:  #76 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_temp_50  #76 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut_tuple_getitem(_coconut_match_temp_57, _coconut_all_fields)  #76 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_58) >= 1:  #76 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_58[0]  #76 (line in Coconut source)
                                _coconut_match_temp_60 = (_coconut.len(_coconut_match_temp_58) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_57, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_58) <= _coconut.len(_coconut.getattr(_coconut_match_temp_57, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_57, "_coconut_data_defaults", {}) and _coconut_match_temp_58[i] == _coconut.getattr(_coconut_match_temp_57, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_57, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_57, "__match_args__") else _coconut.len(_coconut_match_temp_58) == 1  #76 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_59, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2) and (_coconut_match_temp_60):  #76 (line in Coconut source)
                                    _coconut_match_temp_55 = _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)  #76 (line in Coconut source)
                                    _coconut_match_temp_61 = _coconut_match_temp_59[0]  #76 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_59[1]  #76 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_61, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #76 (line in Coconut source)
                                        _coconut_match_temp_56 = _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)  #76 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_61[0]  #76 (line in Coconut source)
                                        _coconut_match_set_name_func = _coconut_match_temp_61[1]  #76 (line in Coconut source)
                                        _coconut_match_check_2 = True  #76 (line in Coconut source)
                        if _coconut_match_check_2:  #76 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #76 (line in Coconut source)
                                x = _coconut_match_set_name_x  #76 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #76 (line in Coconut source)
                                func = _coconut_match_set_name_func  #76 (line in Coconut source)
                            if _coconut_match_set_name_out is not _coconut_sentinel:  #76 (line in Coconut source)
                                out = _coconut_match_set_name_out  #76 (line in Coconut source)
                        if _coconut_match_check_2 and (_coconut_match_temp_55 or _coconut_match_temp_56):  #76 (line in Coconut source)
                            _coconut_match_temp_53 = True  #76 (line in Coconut source)

                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #76 (line in Coconut source)
                        if not _coconut_match_temp_51:  #76 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_self_match(WriterOp, _coconut_match_temp_50)  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                        _coconut_match_temp_63 = False  #76 (line in Coconut source)
                        _coconut_match_temp_64 = False  #76 (line in Coconut source)
                        if _coconut_match_check_2:  #76 (line in Coconut source)
                            _coconut_match_check_2 = False  #76 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #76 (line in Coconut source)
                                _coconut_match_temp_65 = False  #76 (line in Coconut source)
                                _coconut_match_temp_66 = False  #76 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_sentinel  #76 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #76 (line in Coconut source)
                                if (_coconut_match_temp_62) and ((_coconut.isinstance(_coconut_match_temp_50, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_50) == 2):  #76 (line in Coconut source)
                                    _coconut_match_temp_65 = _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)  #76 (line in Coconut source)
                                    _coconut_match_temp_67 = _coconut_match_temp_50[0]  #76 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_50[1]  #76 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_67, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 2):  #76 (line in Coconut source)
                                        _coconut_match_temp_66 = _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)  #76 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_67[0]  #76 (line in Coconut source)
                                        _coconut_match_set_name_func = _coconut_match_temp_67[1]  #76 (line in Coconut source)
                                        _coconut_match_check_2 = True  #76 (line in Coconut source)
                                if _coconut_match_check_2:  #76 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #76 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #76 (line in Coconut source)
                                    if _coconut_match_set_name_func is not _coconut_sentinel:  #76 (line in Coconut source)
                                        func = _coconut_match_set_name_func  #76 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #76 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #76 (line in Coconut source)
                                if _coconut_match_check_2 and (_coconut_match_temp_65 or _coconut_match_temp_66):  #76 (line in Coconut source)
                                    _coconut_match_temp_63 = True  #76 (line in Coconut source)

                            if not _coconut_match_check_2:  #76 (line in Coconut source)
                                _coconut_match_temp_68 = False  #76 (line in Coconut source)
                                _coconut_match_temp_69 = False  #76 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_sentinel  #76 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #76 (line in Coconut source)
                                if not _coconut_match_temp_62:  #76 (line in Coconut source)
                                    _coconut_match_temp_70 = _coconut.getattr(WriterOp, '__match_args__', ())  # type: _coconut.typing.Any  #76 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_70) is not _coconut.tuple:  #76 (line in Coconut source)
                                        raise _coconut.TypeError("WriterOp.__match_args__ must be a tuple")  #76 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_70) < 1:  #76 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'WriterOp' only supports %s)" % (_coconut.len(_coconut_match_temp_70),))  #76 (line in Coconut source)
                                    _coconut_match_temp_71 = _coconut.getattr(_coconut_match_temp_50, _coconut_match_temp_70[0], _coconut_sentinel)  #76 (line in Coconut source)
                                    if (_coconut_match_temp_71 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_71, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_71) == 2):  #76 (line in Coconut source)
                                        _coconut_match_temp_68 = _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)  #76 (line in Coconut source)
                                        _coconut_match_temp_72 = _coconut_match_temp_71[0]  #76 (line in Coconut source)
                                        _coconut_match_set_name_out = _coconut_match_temp_71[1]  #76 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_72, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_72) == 2):  #76 (line in Coconut source)
                                            _coconut_match_temp_69 = _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types)  #76 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #76 (line in Coconut source)
                                            _coconut_match_set_name_func = _coconut_match_temp_72[1]  #76 (line in Coconut source)
                                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                                if _coconut_match_check_2:  #76 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #76 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #76 (line in Coconut source)
                                    if _coconut_match_set_name_func is not _coconut_sentinel:  #76 (line in Coconut source)
                                        func = _coconut_match_set_name_func  #76 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #76 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #76 (line in Coconut source)
                                if _coconut_match_check_2 and (_coconut_match_temp_68 or _coconut_match_temp_69):  #76 (line in Coconut source)
                                    _coconut_match_temp_64 = True  #76 (line in Coconut source)


                        if _coconut_match_check_2 and (_coconut_match_temp_63 or _coconut_match_temp_64):  #76 (line in Coconut source)
                            _coconut_match_temp_54 = True  #76 (line in Coconut source)


                if _coconut_match_check_2 and (_coconut_match_temp_53 or _coconut_match_temp_54):  #76 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pass_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)

            if _coconut_match_check_2:  #76 (line in Coconut source)

                    return _coconut_tail_call_of(WriterOp)((x, func(out)))  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #77 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                m = _coconut_sentinel  #77 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #77 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_73, Polymorphic):  #77 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_73  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_2 = True  #77 (line in Coconut source)
            if _coconut_match_check_2:  #77 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #77 (line in Coconut source)
                    m = _coconut_match_set_name_m  #77 (line in Coconut source)

            if _coconut_match_check_2:  #77 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, pass_)  #77 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #78 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                m = _coconut_sentinel  #78 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #78 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_74  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #78 (line in Coconut source)
                    m = _coconut_match_set_name_m  #78 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(m, "__pass__")):  #78 (line in Coconut source)
                _coconut_match_check_2 = False  #78 (line in Coconut source)

            if _coconut_match_check_2:  #78 (line in Coconut source)

                    if TYPE_CHECKING:  #78 (line in Coconut source)
                        assert (defines)(m, "__pass__")  #78 (line in Coconut source)
                    return _coconut_tail_call_of(method(m, "__pass__"))()  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                m = _coconut_sentinel  #79 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #79 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_75  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #79 (line in Coconut source)
                    m = _coconut_match_set_name_m  #79 (line in Coconut source)

            if _coconut_match_check_2:  #79 (line in Coconut source)

                    raise TypeError("no MonadWriter instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #80 (line in Coconut source)



        if _coconut_match_check_2 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pass_:', _coconut_match_args)  #68 (line in Coconut source)




def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #83 (line in Coconut source)
    """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #86 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #87 (line in Coconut source)
    else:  #87 (line in Coconut source)
        @_coconut_mark_as_match  #87 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
            _coconut_match_check_3 = False  #87 (line in Coconut source)
            _coconut_match_temp_76 = False  #87 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #87 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                a = _coconut_sentinel  #87 (line in Coconut source)
                w = _coconut_sentinel  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #87 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #87 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #87 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #87 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_77, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_77, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_77) == 2):  #87 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut.isinstance(_coconut_match_temp_77, _coconut.str_like_types)  #87 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_77[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_77[1]  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_3 = True  #87 (line in Coconut source)
            if _coconut_match_check_3:  #87 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #87 (line in Coconut source)
                    a = _coconut_match_set_name_a  #87 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #87 (line in Coconut source)
                    w = _coconut_match_set_name_w  #87 (line in Coconut source)
            if _coconut_match_check_3 and (_coconut_match_temp_76):  #87 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((a, w)) => (a, func(w))), listen(m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
            if _coconut_match_check_3 is False:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((a, w)) => (a, func(w))), listen(m))', _coconut_match_args)  #87 (line in Coconut source)
            return (a, func(w))  #87 (line in Coconut source)

    return fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), listen(m))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(pass_)(fmap(lambda a: (a, func), m))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #90 (line in Coconut source)


__all__ = ["WriterOp", "writer", "tell", "listen", "pass_", "listens", "censor"]  #97 (line in Coconut source)
