#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4a59b5b

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Control/Monad/Writer/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Writer.Class: the MonadWriter class (as in Haskell's mtl),
whose writer, tell, listen, listens, pass_, and censor work in any monad
with an output: Writer, WriterT, RWST, and any other monad transformer over
one of those (tell is lifted into it automatically, and listen and pass_
reach the inner output).

Instances: a static __writer__(aw) method, where aw is a (result, output)
pair, and __listen__(self) and __pass__(self) methods. The ones
that a transformer doesn't have are lifted to its inner monad (see
Control.Monad.Trans.Control).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.classes import Generalizable  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import Polymorphic  #17 (line in Coconut source)
from prelude.base.classes import Pure  #17 (line in Coconut source)
from prelude.base.classes import Deferred  #17 (line in Coconut source)
from prelude.base.classes import DeferredBind  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #18 (line in Coconut source)


class MonadWriter(T.Protocol):  #21 (line in Coconut source)
    """
    class (Monoid w, Monad m) => MonadWriter w m | m -> w where
        writer :: (a, w) -> m a
        listen :: m a -> m (a, w)
        pass :: m (a, w -> w) -> m a
    """  #27 (line in Coconut source)
    @staticmethod  #28 (line in Coconut source)
    def __writer__(aw: T.Any, /) -> T.Any:  #29 (line in Coconut source)
        ...  #29 (line in Coconut source)


    def __listen__(self) -> T.Any:  #31 (line in Coconut source)
        ...  #31 (line in Coconut source)


    def __pass__(self) -> T.Any:  #33 (line in Coconut source)
        ...  #33 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #33 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)

class WriterOp(_coconut.collections.namedtuple("WriterOp", ('aw',)), Polymorphic):  #36 (line in Coconut source)
    """
    writer(aw) before it knows what MonadWriter it's in; resolved using the
    __writer__ method, or lifted with __lift__ (see asTypeOf)
    """  #40 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('aw',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (aw,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    if TYPE_CHECKING:  #42 (line in Coconut source)
        @_coconut_tco  #42 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #42 (line in Coconut source)

            _coconut_case_example_0 = example  #44 (line in Coconut source)
            if (defines)(_coconut_case_example_0, "__writer__"):  #44 (line in Coconut source)
                return method(_coconut_case_example_0, "__writer__")(self.aw)  #44 (line in Coconut source)
            _coconut_case_example_1 = _coconut_sentinel  #45 (line in Coconut source)
            if (defines)(_coconut_case_example_1, "__lift__"):  #45 (line in Coconut source)
                return method(_coconut_case_example_1, "__lift__")(self)  #45 (line in Coconut source)
            _coconut_case_example_2 = _coconut_sentinel  #46 (line in Coconut source)
            raise TypeError(f"no MonadWriter instance for {type(_coconut_case_example_2).__name__}")  #47 (line in Coconut source)

    else:  #42 (line in Coconut source)
        @_coconut_tco  #42 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #43 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #44 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #44 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    self = _coconut_match_set_name_self  #44 (line in Coconut source)
                    example = _coconut_match_set_name_example  #44 (line in Coconut source)
                    if (defines)(example, "__writer__"):  #44 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__writer__"))(self.aw)  #44 (line in Coconut source)
                    else:  #44 (line in Coconut source)
                        _coconut_match_check_0 = False  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #45 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #45 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    self = _coconut_match_set_name_self  #45 (line in Coconut source)
                    example = _coconut_match_set_name_example  #45 (line in Coconut source)
                    if (defines)(example, "__lift__"):  #45 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #45 (line in Coconut source)
                    else:  #45 (line in Coconut source)
                        _coconut_match_check_0 = False  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #46 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_4  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    example = _coconut_match_set_name_example  #46 (line in Coconut source)

                    raise TypeError(f"no MonadWriter instance for {type(example).__name__}")  #47 (line in Coconut source)


            if _coconut_match_check_0 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    @_coconut_tco  #49 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #51 (line in Coconut source)
        return _coconut_tail_call_of(DeferredBind)(self, func)  #51 (line in Coconut source)


    def __repr__(self) -> str:  #53 (line in Coconut source)
        return "<writer>"  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('aw',))  #53 (line in Coconut source)

def writer(aw: (_coconut.typing.Tuple[T.Any, T.Any])) -> WriterOp:  #56 (line in Coconut source)
    """
    writer :: MonadWriter w m => (a, w) -> m a
    """  #59 (line in Coconut source)
    return WriterOp(aw)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def tell(w: T.Any) -> WriterOp:  #63 (line in Coconut source)
    """
    tell :: MonadWriter w m => w -> m ()
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(writer)(((), w))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #63 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def listen(m: T.Any) -> T.Any:  #70 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #70 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #77 (line in Coconut source)
            a = _coconut.fields_of(Pure)(m)[0]  #77 (line in Coconut source)
            return Pure((a, mempty))  #77 (line in Coconut source)
        if _coconut.isinstance(m, WriterOp) and _coconut.isinstance(m.aw, _coconut.abc.Sequence) and not _coconut.isinstance(m.aw, (_coconut.str, _coconut.bytes)) and _coconut.len(m.aw) == 2 and _coconut.bool():  #78 (line in Coconut source)
            x = m.aw[0]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            out = m.aw[1]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            return WriterOp(((x, out), out))  #78 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #79 (line in Coconut source)
            _coconut_case_m_0 = m  #79 (line in Coconut source)
            return Deferred(_coconut_case_m_0, listen)  #79 (line in Coconut source)
        _coconut_case_m_1 = m  #80 (line in Coconut source)
        if (defines)(_coconut_case_m_1, "__listen__"):  #80 (line in Coconut source)
            return method(_coconut_case_m_1, "__listen__")()  #80 (line in Coconut source)
        _coconut_case_m_2 = _coconut_sentinel  #81 (line in Coconut source)
        if (defines)(_coconut_case_m_2, "__controlT__"):  #81 (line in Coconut source)
            return _lift_listen(_coconut_case_m_2, listen, _coconut_case_m_2)  #81 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #82 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #82 (line in Coconut source)
            return listen(_coconut_case_m_3.generalize())  #82 (line in Coconut source)
        _coconut_case_m_4 = _coconut_sentinel  #83 (line in Coconut source)
        raise TypeError(f"no MonadWriter instance for {type(_coconut_case_m_4).__name__}")  #84 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #75 (line in Coconut source)
    def listen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    listen :: MonadWriter w m => m a -> m (a, w)
    -- pairs m's result with the output it produced (listen is overridden
    --  by the __listen__ method)
    """  #70 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #70 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #70 (line in Coconut source)
        while True:  #70 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
            if not _coconut_match_check_1:  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Pure):  #77 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_6[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_1 = True  #77 (line in Coconut source)
                if _coconut_match_check_1:  #77 (line in Coconut source)
                    a = _coconut_match_set_name_a  #77 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)((a, mempty))  #77 (line in Coconut source)

            if not _coconut_match_check_1:  #78 (line in Coconut source)
                if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, WriterOp):  #78 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, WriterOp, 'WriterOp', 1)  #78 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #78 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #78 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #78 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #78 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_match_temp_9[1]  #78 (line in Coconut source)
                                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                    _coconut_match_check_1 = True  #78 (line in Coconut source)
                if _coconut_match_check_1:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)
                    out = _coconut_match_set_name_out  #78 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #78 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def listen:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)

                    return WriterOp(((x, out), out))  #78 (line in Coconut source)

            if not _coconut_match_check_1:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #79 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, Polymorphic):  #79 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_10  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    m = _coconut_match_set_name_m  #79 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, listen)  #79 (line in Coconut source)

            if not _coconut_match_check_1:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #80 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)
                    m = _coconut_match_set_name_m  #80 (line in Coconut source)
                    if (defines)(m, "__listen__"):  #80 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__listen__"))()  #80 (line in Coconut source)
                    else:  #80 (line in Coconut source)
                        _coconut_match_check_1 = False  #80 (line in Coconut source)

            if not _coconut_match_check_1:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #81 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    m = _coconut_match_set_name_m  #81 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #81 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_listen)(m, listen, m)  #81 (line in Coconut source)
                    else:  #81 (line in Coconut source)
                        _coconut_match_check_1 = False  #81 (line in Coconut source)

            if not _coconut_match_check_1:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #82 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Generalizable):  #82 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_13  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                if _coconut_match_check_1:  #82 (line in Coconut source)
                    m = _coconut_match_set_name_m  #82 (line in Coconut source)

                    try:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = listen is _coconut_recursive_func_0  #82 (line in Coconut source)
                    except _coconut.NameError:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = False  #82 (line in Coconut source)
                    if _coconut_tre_check_0:  #82 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(m.generalize())  #82 (line in Coconut source)
                        continue  #82 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        return _coconut_tail_call_of(listen)(m.generalize())  #82 (line in Coconut source)


            if not _coconut_match_check_1:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #83 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_14  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    m = _coconut_match_set_name_m  #83 (line in Coconut source)

                    raise TypeError(f"no MonadWriter instance for {type(m).__name__}")  #84 (line in Coconut source)



            if _coconut_match_check_1 is False:  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def listen:', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
            return None  #70 (line in Coconut source)

    _coconut_recursive_func_0 = listen  #70 (line in Coconut source)



if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def pass_(m: T.Any) -> T.Any:  #87 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #87 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut.isinstance(m, Pure) and _coconut.bool():  #94 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Pure)(m)[0]  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #94 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #94 (line in Coconut source)
            a = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            return Pure(a)  #94 (line in Coconut source)
        if _coconut.isinstance(m, WriterOp) and _coconut.isinstance(m.aw, _coconut.abc.Sequence) and not _coconut.isinstance(m.aw, (_coconut.str, _coconut.bytes)) and _coconut.len(m.aw) == 2 and _coconut.bool():  #95 (line in Coconut source)
            _coconut_case_item_1 = m.aw[0]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #95 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #95 (line in Coconut source)
            x = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            func = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            out = m.aw[1]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            return WriterOp((x, func(out)))  #95 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #96 (line in Coconut source)
            _coconut_case_m_5 = m  #96 (line in Coconut source)
            return Deferred(_coconut_case_m_5, pass_)  #96 (line in Coconut source)
        _coconut_case_m_6 = m  #97 (line in Coconut source)
        if (defines)(_coconut_case_m_6, "__pass__"):  #97 (line in Coconut source)
            return method(_coconut_case_m_6, "__pass__")()  #97 (line in Coconut source)
        _coconut_case_m_7 = _coconut_sentinel  #98 (line in Coconut source)
        if (defines)(_coconut_case_m_7, "__controlT__"):  #98 (line in Coconut source)
            return _lift_pass(_coconut_case_m_7, pass_, _coconut_case_m_7)  #98 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_3):  #99 (line in Coconut source)
            _coconut_case_m_8 = _coconut_sentinel  #99 (line in Coconut source)
            return pass_(_coconut_case_m_8.generalize())  #99 (line in Coconut source)
        _coconut_case_m_9 = _coconut_sentinel  #100 (line in Coconut source)
        raise TypeError(f"no MonadWriter instance for {type(_coconut_case_m_9).__name__}")  #101 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #92 (line in Coconut source)
    def pass_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    pass :: MonadWriter w m => m (a, w -> w) -> m a
    -- m returns a result and a function, which is applied to m's output
    --  (pass_ is overridden by the __pass__ method)
    """  #87 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #87 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #87 (line in Coconut source)
        while True:  #87 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
            if not _coconut_match_check_2:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Pure):  #94 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #94 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #94 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #94 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_17[0]  #94 (line in Coconut source)
                                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                    _coconut_match_check_2 = True  #94 (line in Coconut source)
                if _coconut_match_check_2:  #94 (line in Coconut source)
                    a = _coconut_match_set_name_a  #94 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #94 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pass_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)

                    return _coconut_tail_call_of(Pure)(a)  #94 (line in Coconut source)

            if not _coconut_match_check_2:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, WriterOp):  #95 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, WriterOp, 'WriterOp', 1)  #95 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #95 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #95 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #95 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_20[0]  #95 (line in Coconut source)
                                _coconut_match_set_name_out = _coconut_match_temp_20[1]  #95 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #95 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #95 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_21[1]  #95 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                        _coconut_match_check_2 = True  #95 (line in Coconut source)
                if _coconut_match_check_2:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)
                    func = _coconut_match_set_name_func  #95 (line in Coconut source)
                    out = _coconut_match_set_name_out  #95 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #95 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pass_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

                    return WriterOp((x, func(out)))  #95 (line in Coconut source)

            if not _coconut_match_check_2:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #96 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, Polymorphic):  #96 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_22  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_2 = True  #96 (line in Coconut source)
                if _coconut_match_check_2:  #96 (line in Coconut source)
                    m = _coconut_match_set_name_m  #96 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, pass_)  #96 (line in Coconut source)

            if not _coconut_match_check_2:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #97 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_23  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_2 = True  #97 (line in Coconut source)
                if _coconut_match_check_2:  #97 (line in Coconut source)
                    m = _coconut_match_set_name_m  #97 (line in Coconut source)
                    if (defines)(m, "__pass__"):  #97 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__pass__"))()  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_check_2 = False  #97 (line in Coconut source)

            if not _coconut_match_check_2:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #98 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_24  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_2 = True  #98 (line in Coconut source)
                if _coconut_match_check_2:  #98 (line in Coconut source)
                    m = _coconut_match_set_name_m  #98 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #98 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_pass)(m, pass_, m)  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        _coconut_match_check_2 = False  #98 (line in Coconut source)

            if not _coconut_match_check_2:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #99 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, Generalizable):  #99 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_25  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_2 = True  #99 (line in Coconut source)
                if _coconut_match_check_2:  #99 (line in Coconut source)
                    m = _coconut_match_set_name_m  #99 (line in Coconut source)

                    try:  #99 (line in Coconut source)
                        _coconut_tre_check_0 = pass_ is _coconut_recursive_func_1  #99 (line in Coconut source)
                    except _coconut.NameError:  #99 (line in Coconut source)
                        _coconut_tre_check_0 = False  #99 (line in Coconut source)
                    if _coconut_tre_check_0:  #99 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(m.generalize())  #99 (line in Coconut source)
                        continue  #99 (line in Coconut source)
                    else:  #99 (line in Coconut source)
                        return _coconut_tail_call_of(pass_)(m.generalize())  #99 (line in Coconut source)


            if not _coconut_match_check_2:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #100 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_26  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_2 = True  #100 (line in Coconut source)
                if _coconut_match_check_2:  #100 (line in Coconut source)
                    m = _coconut_match_set_name_m  #100 (line in Coconut source)

                    raise TypeError(f"no MonadWriter instance for {type(m).__name__}")  #101 (line in Coconut source)



            if _coconut_match_check_2 is False:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def pass_:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
            return None  #87 (line in Coconut source)

    _coconut_recursive_func_1 = pass_  #87 (line in Coconut source)



@_coconut_tco  #104 (line in Coconut source)
def listens(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    listens :: MonadWriter w m => (w -> b) -> m a -> m (a, b)
    """  #107 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #108 (line in Coconut source)
    else:  #108 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #108 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
            _coconut_match_check_3 = False  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #108 (line in Coconut source)
                a = _coconut_sentinel  #108 (line in Coconut source)
                w = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #108 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #108 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_27[0]  #108 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_27[1]  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_3 = True  #108 (line in Coconut source)
            if _coconut_match_check_3:  #108 (line in Coconut source)
                a = _coconut_match_set_name_a  #108 (line in Coconut source)
                w = _coconut_match_set_name_w  #108 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #108 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((a, w)) => (a, func(w))), listen(m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)
            if _coconut_match_check_3 is False:  #108 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((a, w)) => (a, func(w))), listen(m))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
            return (a, func(w))  #108 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, func(w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), listen(m))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listens)  #104 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #111 (line in Coconut source)
    """
    censor :: MonadWriter w m => (w -> w) -> m a -> m a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(pass_)(fmap(lambda a: (a, func), m))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #111 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "WriterOp",  #119 (line in Coconut source)
    "writer",  #120 (line in Coconut source)
    "tell",  #121 (line in Coconut source)
    "listen",  #122 (line in Coconut source)
    "pass_",  #123 (line in Coconut source)
    "listens",  #124 (line in Coconut source)
    "censor",  #125 (line in Coconut source)
    "MonadWriter"]  #126 (line in Coconut source)
