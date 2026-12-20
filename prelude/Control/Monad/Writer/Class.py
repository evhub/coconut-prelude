#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a24fc9f

# Compiled with Coconut version 3.3.1-post_dev18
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
_coconut_header_info = ('3.3.1-post_dev18', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.classes import Polymorphic  #15 (line in Coconut source)
from prelude.base.classes import Pure  #15 (line in Coconut source)
from prelude.base.classes import Deferred  #15 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)


class WriterOp(_coconut.collections.namedtuple("WriterOp", ('aw',)), Polymorphic):  #18 (line in Coconut source)
    """
    writer(aw) before it knows what MonadWriter it's in; resolved using the
    __writer__ method, or lifted with __lift__ (see asTypeOf)
    """  #22 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('aw',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (aw,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        @_coconut_tco  #24 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #24 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        @_coconut_tco  #24 (line in Coconut source)
        @_coconut_mark_as_match  #25 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #26 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #26 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #26 (line in Coconut source)
                if TYPE_CHECKING:  #26 (line in Coconut source)
                    self = _coconut_sentinel  #26 (line in Coconut source)
                    example = _coconut_sentinel  #26 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #26 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #26 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #26 (line in Coconut source)
                    if not _coconut_match_kwargs:  #26 (line in Coconut source)
                        _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #26 (line in Coconut source)
                        self = _coconut_match_set_name_self  #26 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #26 (line in Coconut source)
                        example = _coconut_match_set_name_example  #26 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(example, "__writer__")):  #26 (line in Coconut source)
                    _coconut_match_check_0 = False  #26 (line in Coconut source)

                if _coconut_match_check_0:  #26 (line in Coconut source)

                        if TYPE_CHECKING:  #26 (line in Coconut source)
                            assert (hasattr)(example, "__writer__")  #26 (line in Coconut source)
                        return _coconut_tail_call_of(example.__writer__)(self.aw)  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #27 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #27 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #27 (line in Coconut source)
                if TYPE_CHECKING:  #27 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #27 (line in Coconut source)
                    self = _coconut_sentinel  #27 (line in Coconut source)
                    example = _coconut_sentinel  #27 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #27 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #27 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #27 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #27 (line in Coconut source)
                    if not _coconut_match_kwargs:  #27 (line in Coconut source)
                        _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #27 (line in Coconut source)
                        self = _coconut_match_set_name_self  #27 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #27 (line in Coconut source)
                        example = _coconut_match_set_name_example  #27 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(example, "__lift__")):  #27 (line in Coconut source)
                    _coconut_match_check_0 = False  #27 (line in Coconut source)

                if _coconut_match_check_0:  #27 (line in Coconut source)

                        if TYPE_CHECKING:  #27 (line in Coconut source)
                            assert (hasattr)(example, "__lift__")  #27 (line in Coconut source)
                        return _coconut_tail_call_of(example.__lift__)(self)  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #28 (line in Coconut source)
                if TYPE_CHECKING:  #28 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #28 (line in Coconut source)
                    example = _coconut_sentinel  #28 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #28 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_4  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #28 (line in Coconut source)
                        example = _coconut_match_set_name_example  #28 (line in Coconut source)

                if _coconut_match_check_0:  #28 (line in Coconut source)

                        raise TypeError("no MonadWriter instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #29 (line in Coconut source)


            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args)  #24 (line in Coconut source)




    @_coconut_tco  #31 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #31 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #33 (line in Coconut source)


    def __repr__(self) -> str:  #35 (line in Coconut source)
        return "<writer>"  #35 (line in Coconut source)



@_coconut_tco  #38 (line in Coconut source)
def writer(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterOp:  #38 (line in Coconut source)
    """
    writer :: MonadWriter w m => (a, w) -> m a
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(WriterOp)(aw)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def tell(w: T.Any) -> WriterOp:  #45 (line in Coconut source)
    """
    tell :: MonadWriter w m => w -> m ()
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(writer)(((), w))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #45 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def listen(m: T.Any) -> T.Any:  #52 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #52 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    @_coconut_mark_as_match  #57 (line in Coconut source)
    def listen(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #52 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #52 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #52 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #52 (line in Coconut source)
        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #52 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #52 (line in Coconut source)
        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_sentinel  #59 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_sentinel  #59 (line in Coconut source)
                _coconut_match_temp_7 = False  # type: _coconut.bool  #59 (line in Coconut source)
                a = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #59 (line in Coconut source)
                _coconut_match_temp_8 = Pure  #59 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, _coconut_match_temp_8)):  #59 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                _coconut_match_check_1 = False  #59 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #59 (line in Coconut source)
                    if _coconut_match_temp_6:  #59 (line in Coconut source)
                        if TYPE_CHECKING:  #59 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_5  #59 (line in Coconut source)
                        else:  #59 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_match_temp_5, _coconut_all_fields)  #59 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_9) >= 1:  #59 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_9[0]  #59 (line in Coconut source)
                            _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_5, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #59 (line in Coconut source)
                            if _coconut_match_temp_10:  #59 (line in Coconut source)
                                _coconut_match_check_1 = True  #59 (line in Coconut source)
                    if _coconut_match_check_1:  #59 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #59 (line in Coconut source)
                            a = _coconut_match_set_name_a  #59 (line in Coconut source)

                if not _coconut_match_check_1:  #59 (line in Coconut source)
                    if not _coconut_match_temp_6:  #59 (line in Coconut source)
                        if TYPE_CHECKING:  #59 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_5, Pure)  #59 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_self_match(Pure, _coconut_match_temp_5)  #59 (line in Coconut source)
                        else:  #59 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_self_match(Pure, _coconut_match_temp_5)  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)
                    if _coconut_match_check_1:  #59 (line in Coconut source)
                        _coconut_match_check_1 = False  #59 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #59 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #59 (line in Coconut source)
                            if _coconut_match_temp_7:  #59 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_5  #59 (line in Coconut source)
                                _coconut_match_check_1 = True  #59 (line in Coconut source)
                            if _coconut_match_check_1:  #59 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #59 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #59 (line in Coconut source)

                        if not _coconut_match_check_1:  #59 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #59 (line in Coconut source)
                            if not _coconut_match_temp_7:  #59 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #59 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_11) is not _coconut.tuple:  #59 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #59 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_11) < 1:  #59 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_11),))  #59 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_5, _coconut_match_temp_11[0], _coconut_sentinel)  #59 (line in Coconut source)
                                if _coconut_match_temp_12 is not _coconut_sentinel:  #59 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_12  #59 (line in Coconut source)
                                    _coconut_match_check_1 = True  #59 (line in Coconut source)
                            if _coconut_match_check_1:  #59 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #59 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #59 (line in Coconut source)





            if _coconut_match_check_1:  #59 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)((a, mempty))  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], WriterOp)):  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_sentinel  #60 (line in Coconut source)
                    x = _coconut_sentinel  #60 (line in Coconut source)
                    out = _coconut_sentinel  #60 (line in Coconut source)
                if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_15 = WriterOp  #60 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, _coconut_match_temp_15)):  #60 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
                _coconut_match_temp_16 = False  #60 (line in Coconut source)
                _coconut_match_temp_17 = False  #60 (line in Coconut source)
                if _coconut_match_check_1:  #60 (line in Coconut source)
                    _coconut_match_check_1 = False  #60 (line in Coconut source)
                    if not _coconut_match_check_1:  #60 (line in Coconut source)
                        _coconut_match_temp_18 = False  #60 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #60 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_sentinel  #60 (line in Coconut source)
                        if _coconut_match_temp_14:  #60 (line in Coconut source)
                            if TYPE_CHECKING:  #60 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_13, WriterOp)  #60 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_13  #60 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19  #60 (line in Coconut source)
                            else:  #60 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_temp_13  #60 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_tuple_getitem(_coconut_match_temp_19, _coconut_all_fields)  #60 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_20) >= 1:  #60 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_20[0]  #60 (line in Coconut source)
                                _coconut_match_temp_22 = (_coconut.len(_coconut_match_temp_20) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_20) <= _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {}) and _coconut_match_temp_20[i] == _coconut.getattr(_coconut_match_temp_19, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_19, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_19, "__match_args__") else _coconut.len(_coconut_match_temp_20) == 1  #60 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_21, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut_match_temp_22):  #60 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)  #60 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #60 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_21[1]  #60 (line in Coconut source)
                                    _coconut_match_check_1 = True  #60 (line in Coconut source)
                        if _coconut_match_check_1:  #60 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #60 (line in Coconut source)
                                x = _coconut_match_set_name_x  #60 (line in Coconut source)
                            if _coconut_match_set_name_out is not _coconut_sentinel:  #60 (line in Coconut source)
                                out = _coconut_match_set_name_out  #60 (line in Coconut source)
                        if _coconut_match_check_1 and (_coconut_match_temp_18):  #60 (line in Coconut source)
                            _coconut_match_temp_16 = True  #60 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #60 (line in Coconut source)
                        if not _coconut_match_temp_14:  #60 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_self_match(WriterOp, _coconut_match_temp_13)  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
                        _coconut_match_temp_24 = False  #60 (line in Coconut source)
                        _coconut_match_temp_25 = False  #60 (line in Coconut source)
                        if _coconut_match_check_1:  #60 (line in Coconut source)
                            _coconut_match_check_1 = False  #60 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #60 (line in Coconut source)
                                _coconut_match_temp_26 = False  #60 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #60 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #60 (line in Coconut source)
                                if (_coconut_match_temp_23) and ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #60 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #60 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_13[0]  #60 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_13[1]  #60 (line in Coconut source)
                                    _coconut_match_check_1 = True  #60 (line in Coconut source)
                                if _coconut_match_check_1:  #60 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #60 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #60 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #60 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #60 (line in Coconut source)
                                if _coconut_match_check_1 and (_coconut_match_temp_26):  #60 (line in Coconut source)
                                    _coconut_match_temp_24 = True  #60 (line in Coconut source)

                            if not _coconut_match_check_1:  #60 (line in Coconut source)
                                _coconut_match_temp_27 = False  #60 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #60 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #60 (line in Coconut source)
                                if not _coconut_match_temp_23:  #60 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut.getattr(WriterOp, '__match_args__', ())  # type: _coconut.typing.Any  #60 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_28) is not _coconut.tuple:  #60 (line in Coconut source)
                                        raise _coconut.TypeError("WriterOp.__match_args__ must be a tuple")  #60 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_28) < 1:  #60 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'WriterOp' only supports %s)" % (_coconut.len(_coconut_match_temp_28),))  #60 (line in Coconut source)
                                    _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_13, _coconut_match_temp_28[0], _coconut_sentinel)  #60 (line in Coconut source)
                                    if (_coconut_match_temp_29 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_29, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #60 (line in Coconut source)
                                        _coconut_match_temp_27 = _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)  #60 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #60 (line in Coconut source)
                                        _coconut_match_set_name_out = _coconut_match_temp_29[1]  #60 (line in Coconut source)
                                        _coconut_match_check_1 = True  #60 (line in Coconut source)
                                if _coconut_match_check_1:  #60 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #60 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #60 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #60 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #60 (line in Coconut source)
                                if _coconut_match_check_1 and (_coconut_match_temp_27):  #60 (line in Coconut source)
                                    _coconut_match_temp_25 = True  #60 (line in Coconut source)


                        if _coconut_match_check_1 and (_coconut_match_temp_24 or _coconut_match_temp_25):  #60 (line in Coconut source)
                            _coconut_match_temp_17 = True  #60 (line in Coconut source)


                if _coconut_match_check_1 and (_coconut_match_temp_16 or _coconut_match_temp_17):  #60 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def listen:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)

            if _coconut_match_check_1:  #60 (line in Coconut source)

                    return _coconut_tail_call_of(WriterOp)(((x, out), out))  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #61 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                m = _coconut_sentinel  #61 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #61 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, Polymorphic):  #61 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_30  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #61 (line in Coconut source)
                    m = _coconut_match_set_name_m  #61 (line in Coconut source)

            if _coconut_match_check_1:  #61 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, listen)  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #62 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                m = _coconut_sentinel  #62 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #62 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_31  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #62 (line in Coconut source)
                    m = _coconut_match_set_name_m  #62 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(m, "__listen__")):  #62 (line in Coconut source)
                _coconut_match_check_1 = False  #62 (line in Coconut source)

            if _coconut_match_check_1:  #62 (line in Coconut source)

                    if TYPE_CHECKING:  #62 (line in Coconut source)
                        assert (hasattr)(m, "__listen__")  #62 (line in Coconut source)
                    return _coconut_tail_call_of(m.__listen__)()  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                m = _coconut_sentinel  #63 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #63 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_32  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #63 (line in Coconut source)
                    m = _coconut_match_set_name_m  #63 (line in Coconut source)

            if _coconut_match_check_1:  #63 (line in Coconut source)

                    raise TypeError("no MonadWriter instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #64 (line in Coconut source)



        if _coconut_match_check_1 is False:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def listen:', _coconut_match_args)  #52 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def pass_(m: T.Any) -> T.Any:  #67 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_mark_as_match  #72 (line in Coconut source)
    def pass_(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #67 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #67 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #67 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
        if not _coconut_match_check_2:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_temp_35 = False  # type: _coconut.bool  #74 (line in Coconut source)
                a = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_36 = Pure  #74 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_33, _coconut_match_temp_36)):  #74 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_36, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_36)  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_2 = True  #74 (line in Coconut source)
            _coconut_match_temp_37 = False  #74 (line in Coconut source)
            _coconut_match_temp_38 = False  #74 (line in Coconut source)
            if _coconut_match_check_2:  #74 (line in Coconut source)
                _coconut_match_check_2 = False  #74 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_match_temp_39 = False  #74 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
                    if _coconut_match_temp_34:  #74 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_33  #74 (line in Coconut source)
                        if TYPE_CHECKING:  #74 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40  #74 (line in Coconut source)
                        else:  #74 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_tuple_getitem(_coconut_match_temp_40, _coconut_all_fields)  #74 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_41) >= 1:  #74 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_temp_41[0]  #74 (line in Coconut source)
                            _coconut_match_temp_43 = (_coconut.len(_coconut_match_temp_41) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_40, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_41) <= _coconut.len(_coconut.getattr(_coconut_match_temp_40, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_40, "_coconut_data_defaults", {}) and _coconut_match_temp_41[i] == _coconut.getattr(_coconut_match_temp_40, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_40, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_40, "__match_args__") else _coconut.len(_coconut_match_temp_41) == 1  #74 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_42, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2) and (_coconut_match_temp_43):  #74 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)  #74 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_42[0]  #74 (line in Coconut source)
                                _coconut_match_check_2 = True  #74 (line in Coconut source)
                    if _coconut_match_check_2:  #74 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #74 (line in Coconut source)
                            a = _coconut_match_set_name_a  #74 (line in Coconut source)
                    if _coconut_match_check_2 and (_coconut_match_temp_39):  #74 (line in Coconut source)
                        _coconut_match_temp_37 = True  #74 (line in Coconut source)

                if not _coconut_match_check_2:  #74 (line in Coconut source)
                    if not _coconut_match_temp_34:  #74 (line in Coconut source)
                        if TYPE_CHECKING:  #74 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_33, Pure)  #74 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_self_match(Pure, _coconut_match_temp_33)  #74 (line in Coconut source)
                        else:  #74 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_self_match(Pure, _coconut_match_temp_33)  #74 (line in Coconut source)
                        _coconut_match_check_2 = True  #74 (line in Coconut source)
                    _coconut_match_temp_44 = False  #74 (line in Coconut source)
                    _coconut_match_temp_45 = False  #74 (line in Coconut source)
                    if _coconut_match_check_2:  #74 (line in Coconut source)
                        _coconut_match_check_2 = False  #74 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #74 (line in Coconut source)
                            _coconut_match_temp_46 = False  #74 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
                            if (_coconut_match_temp_35) and ((_coconut.isinstance(_coconut_match_temp_33, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #74 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)  #74 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_33[0]  #74 (line in Coconut source)
                                _coconut_match_check_2 = True  #74 (line in Coconut source)
                            if _coconut_match_check_2:  #74 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #74 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #74 (line in Coconut source)
                            if _coconut_match_check_2 and (_coconut_match_temp_46):  #74 (line in Coconut source)
                                _coconut_match_temp_44 = True  #74 (line in Coconut source)

                        if not _coconut_match_check_2:  #74 (line in Coconut source)
                            _coconut_match_temp_47 = False  #74 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
                            if not _coconut_match_temp_35:  #74 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #74 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_48) is not _coconut.tuple:  #74 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #74 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_48) < 1:  #74 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #74 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_33, _coconut_match_temp_48[0], _coconut_sentinel)  #74 (line in Coconut source)
                                if (_coconut_match_temp_49 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_49, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #74 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)  #74 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_49[0]  #74 (line in Coconut source)
                                    _coconut_match_check_2 = True  #74 (line in Coconut source)
                            if _coconut_match_check_2:  #74 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #74 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #74 (line in Coconut source)
                            if _coconut_match_check_2 and (_coconut_match_temp_47):  #74 (line in Coconut source)
                                _coconut_match_temp_45 = True  #74 (line in Coconut source)


                    if _coconut_match_check_2 and (_coconut_match_temp_44 or _coconut_match_temp_45):  #74 (line in Coconut source)
                        _coconut_match_temp_38 = True  #74 (line in Coconut source)


            if _coconut_match_check_2 and (_coconut_match_temp_37 or _coconut_match_temp_38):  #74 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pass_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)

            if _coconut_match_check_2:  #74 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)(a)  #74 (line in Coconut source)

        if not _coconut_match_check_2:  #75 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], WriterOp)):  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
                if TYPE_CHECKING:  #75 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_sentinel  #75 (line in Coconut source)
                    x = _coconut_sentinel  #75 (line in Coconut source)
                    func = _coconut_sentinel  #75 (line in Coconut source)
                    out = _coconut_sentinel  #75 (line in Coconut source)
                if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #75 (line in Coconut source)
                    _coconut_match_temp_52 = WriterOp  #75 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_50, _coconut_match_temp_52)):  #75 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_52, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_52)  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_2 = True  #75 (line in Coconut source)
                _coconut_match_temp_53 = False  #75 (line in Coconut source)
                _coconut_match_temp_54 = False  #75 (line in Coconut source)
                if _coconut_match_check_2:  #75 (line in Coconut source)
                    _coconut_match_check_2 = False  #75 (line in Coconut source)
                    if not _coconut_match_check_2:  #75 (line in Coconut source)
                        _coconut_match_temp_55 = False  #75 (line in Coconut source)
                        _coconut_match_temp_56 = False  #75 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #75 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_sentinel  #75 (line in Coconut source)
                        if _coconut_match_temp_51:  #75 (line in Coconut source)
                            if TYPE_CHECKING:  #75 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_50, WriterOp)  #75 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_temp_50  #75 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut_match_temp_57  #75 (line in Coconut source)
                            else:  #75 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_temp_50  #75 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut_tuple_getitem(_coconut_match_temp_57, _coconut_all_fields)  #75 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_58) >= 1:  #75 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_58[0]  #75 (line in Coconut source)
                                _coconut_match_temp_60 = (_coconut.len(_coconut_match_temp_58) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_57, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_58) <= _coconut.len(_coconut.getattr(_coconut_match_temp_57, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_57, "_coconut_data_defaults", {}) and _coconut_match_temp_58[i] == _coconut.getattr(_coconut_match_temp_57, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_57, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_57, "__match_args__") else _coconut.len(_coconut_match_temp_58) == 1  #75 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_59, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2) and (_coconut_match_temp_60):  #75 (line in Coconut source)
                                    _coconut_match_temp_55 = _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)  #75 (line in Coconut source)
                                    _coconut_match_temp_61 = _coconut_match_temp_59[0]  #75 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_59[1]  #75 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_61, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #75 (line in Coconut source)
                                        _coconut_match_temp_56 = _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)  #75 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_61[0]  #75 (line in Coconut source)
                                        _coconut_match_set_name_func = _coconut_match_temp_61[1]  #75 (line in Coconut source)
                                        _coconut_match_check_2 = True  #75 (line in Coconut source)
                        if _coconut_match_check_2:  #75 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #75 (line in Coconut source)
                                x = _coconut_match_set_name_x  #75 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #75 (line in Coconut source)
                                func = _coconut_match_set_name_func  #75 (line in Coconut source)
                            if _coconut_match_set_name_out is not _coconut_sentinel:  #75 (line in Coconut source)
                                out = _coconut_match_set_name_out  #75 (line in Coconut source)
                        if _coconut_match_check_2 and (_coconut_match_temp_55 or _coconut_match_temp_56):  #75 (line in Coconut source)
                            _coconut_match_temp_53 = True  #75 (line in Coconut source)

                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #75 (line in Coconut source)
                        if not _coconut_match_temp_51:  #75 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_self_match(WriterOp, _coconut_match_temp_50)  #75 (line in Coconut source)
                            _coconut_match_check_2 = True  #75 (line in Coconut source)
                        _coconut_match_temp_63 = False  #75 (line in Coconut source)
                        _coconut_match_temp_64 = False  #75 (line in Coconut source)
                        if _coconut_match_check_2:  #75 (line in Coconut source)
                            _coconut_match_check_2 = False  #75 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #75 (line in Coconut source)
                                _coconut_match_temp_65 = False  #75 (line in Coconut source)
                                _coconut_match_temp_66 = False  #75 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_sentinel  #75 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #75 (line in Coconut source)
                                if (_coconut_match_temp_62) and ((_coconut.isinstance(_coconut_match_temp_50, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_50) == 2):  #75 (line in Coconut source)
                                    _coconut_match_temp_65 = _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)  #75 (line in Coconut source)
                                    _coconut_match_temp_67 = _coconut_match_temp_50[0]  #75 (line in Coconut source)
                                    _coconut_match_set_name_out = _coconut_match_temp_50[1]  #75 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_67, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 2):  #75 (line in Coconut source)
                                        _coconut_match_temp_66 = _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)  #75 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_67[0]  #75 (line in Coconut source)
                                        _coconut_match_set_name_func = _coconut_match_temp_67[1]  #75 (line in Coconut source)
                                        _coconut_match_check_2 = True  #75 (line in Coconut source)
                                if _coconut_match_check_2:  #75 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #75 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #75 (line in Coconut source)
                                    if _coconut_match_set_name_func is not _coconut_sentinel:  #75 (line in Coconut source)
                                        func = _coconut_match_set_name_func  #75 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #75 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #75 (line in Coconut source)
                                if _coconut_match_check_2 and (_coconut_match_temp_65 or _coconut_match_temp_66):  #75 (line in Coconut source)
                                    _coconut_match_temp_63 = True  #75 (line in Coconut source)

                            if not _coconut_match_check_2:  #75 (line in Coconut source)
                                _coconut_match_temp_68 = False  #75 (line in Coconut source)
                                _coconut_match_temp_69 = False  #75 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_sentinel  #75 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_sentinel  #75 (line in Coconut source)
                                if not _coconut_match_temp_62:  #75 (line in Coconut source)
                                    _coconut_match_temp_70 = _coconut.getattr(WriterOp, '__match_args__', ())  # type: _coconut.typing.Any  #75 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_70) is not _coconut.tuple:  #75 (line in Coconut source)
                                        raise _coconut.TypeError("WriterOp.__match_args__ must be a tuple")  #75 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_70) < 1:  #75 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'WriterOp' only supports %s)" % (_coconut.len(_coconut_match_temp_70),))  #75 (line in Coconut source)
                                    _coconut_match_temp_71 = _coconut.getattr(_coconut_match_temp_50, _coconut_match_temp_70[0], _coconut_sentinel)  #75 (line in Coconut source)
                                    if (_coconut_match_temp_71 is not _coconut_sentinel) and ((_coconut.isinstance(_coconut_match_temp_71, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_71) == 2):  #75 (line in Coconut source)
                                        _coconut_match_temp_68 = _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)  #75 (line in Coconut source)
                                        _coconut_match_temp_72 = _coconut_match_temp_71[0]  #75 (line in Coconut source)
                                        _coconut_match_set_name_out = _coconut_match_temp_71[1]  #75 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_72, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_72) == 2):  #75 (line in Coconut source)
                                            _coconut_match_temp_69 = _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types)  #75 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #75 (line in Coconut source)
                                            _coconut_match_set_name_func = _coconut_match_temp_72[1]  #75 (line in Coconut source)
                                            _coconut_match_check_2 = True  #75 (line in Coconut source)
                                if _coconut_match_check_2:  #75 (line in Coconut source)
                                    if _coconut_match_set_name_x is not _coconut_sentinel:  #75 (line in Coconut source)
                                        x = _coconut_match_set_name_x  #75 (line in Coconut source)
                                    if _coconut_match_set_name_func is not _coconut_sentinel:  #75 (line in Coconut source)
                                        func = _coconut_match_set_name_func  #75 (line in Coconut source)
                                    if _coconut_match_set_name_out is not _coconut_sentinel:  #75 (line in Coconut source)
                                        out = _coconut_match_set_name_out  #75 (line in Coconut source)
                                if _coconut_match_check_2 and (_coconut_match_temp_68 or _coconut_match_temp_69):  #75 (line in Coconut source)
                                    _coconut_match_temp_64 = True  #75 (line in Coconut source)


                        if _coconut_match_check_2 and (_coconut_match_temp_63 or _coconut_match_temp_64):  #75 (line in Coconut source)
                            _coconut_match_temp_54 = True  #75 (line in Coconut source)


                if _coconut_match_check_2 and (_coconut_match_temp_53 or _coconut_match_temp_54):  #75 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pass_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)

            if _coconut_match_check_2:  #75 (line in Coconut source)

                    return _coconut_tail_call_of(WriterOp)((x, func(out)))  #75 (line in Coconut source)

        if not _coconut_match_check_2:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #76 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                m = _coconut_sentinel  #76 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #76 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_73, Polymorphic):  #76 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_73  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_2 = True  #76 (line in Coconut source)
            if _coconut_match_check_2:  #76 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #76 (line in Coconut source)
                    m = _coconut_match_set_name_m  #76 (line in Coconut source)

            if _coconut_match_check_2:  #76 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, pass_)  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #77 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                m = _coconut_sentinel  #77 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #77 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_74  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_2 = True  #77 (line in Coconut source)
            if _coconut_match_check_2:  #77 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #77 (line in Coconut source)
                    m = _coconut_match_set_name_m  #77 (line in Coconut source)
            if _coconut_match_check_2 and not ((hasattr)(m, "__pass__")):  #77 (line in Coconut source)
                _coconut_match_check_2 = False  #77 (line in Coconut source)

            if _coconut_match_check_2:  #77 (line in Coconut source)

                    if TYPE_CHECKING:  #77 (line in Coconut source)
                        assert (hasattr)(m, "__pass__")  #77 (line in Coconut source)
                    return _coconut_tail_call_of(m.__pass__)()  #77 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                m = _coconut_sentinel  #78 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #78 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_75  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #78 (line in Coconut source)
                    m = _coconut_match_set_name_m  #78 (line in Coconut source)

            if _coconut_match_check_2:  #78 (line in Coconut source)

                    raise TypeError("no MonadWriter instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #79 (line in Coconut source)



        if _coconut_match_check_2 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pass_:', _coconut_match_args)  #67 (line in Coconut source)




def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #82 (line in Coconut source)
    """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #85 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        @_coconut_mark_as_match  #86 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
            _coconut_match_check_3 = False  #86 (line in Coconut source)
            _coconut_match_temp_76 = False  #86 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                a = _coconut_sentinel  #86 (line in Coconut source)
                w = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #86 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #86 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_77, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_77, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_77) == 2):  #86 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut.isinstance(_coconut_match_temp_77, _coconut.str_like_types)  #86 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_77[0]  #86 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_77[1]  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_3 = True  #86 (line in Coconut source)
            if _coconut_match_check_3:  #86 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #86 (line in Coconut source)
                    a = _coconut_match_set_name_a  #86 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #86 (line in Coconut source)
                    w = _coconut_match_set_name_w  #86 (line in Coconut source)
            if _coconut_match_check_3 and (_coconut_match_temp_76):  #86 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((a, w)) => (a, func(w))), listen(m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
            if _coconut_match_check_3 is False:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((a, w)) => (a, func(w))), listen(m))', _coconut_match_args)  #86 (line in Coconut source)
            return (a, func(w))  #86 (line in Coconut source)

    return fmap((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), listen(m))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #89 (line in Coconut source)
    """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(pass_)(fmap(lambda a: (a, func), m))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #89 (line in Coconut source)


__all__ = ["WriterOp", "writer", "tell", "listen", "pass_", "listens", "censor"]  #96 (line in Coconut source)
