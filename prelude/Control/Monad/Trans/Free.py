#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb83209f3

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Free.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Free (the free package): the free monad transformer,
programs of instructions from a functor f (see Control.Monad.Free) that can
also run actions of a monad m in between.

    @do
    async def ask_name():
        await lift(putStrLn("Hi!"))
        name = await liftF(Prompt("Name? ", ident))
        return pure(name)

    iterT(alg, ask_name())  # where alg runs a Prompt in IO

runFreeT(m) runs m up to its next instruction: it gives an action of m whose
result is Pure(x) if the program finished, or Free(fx) if it got to the
instruction fx, whose fields hold the rest of the program.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.base.types import either  #21 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import fmapConst  #22 (line in Coconut source)
from prelude.base.classes import Monadic  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import join  #22 (line in Coconut source)
from prelude.base.classes import lift  #22 (line in Coconut source)
from prelude.base.classes import liftIO  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.classes import Deferred  #22 (line in Coconut source)
from prelude.base.classes import Pure as _PurePlaceholder  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #35 (line in Coconut source)
from prelude.base.trampoline import Bind  #36 (line in Coconut source)
import prelude.Control.Monad.Free as _F  #37 (line in Coconut source)


class _coconut_union_FreeF(_coconut.union_base):  #40 (line in Coconut source)
    """
    data FreeF f a b = Pure a | Free (f b)
    -- the base functor of Free: a finished program, or an instruction
    """  #44 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pure], _coconut.typing.Type[Free]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FreeF]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Free')  #40 (line in Coconut source)

    if TYPE_CHECKING:  #49 (line in Coconut source)
        def __fmap__(self: FreeF, func: _coconut.typing.Callable[[T.Any], T.Any]) -> FreeF:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #49 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: FreeF, func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)
            if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Free):  #49 (line in Coconut source)
                pass  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                _coconut.match_must_be_total(self)  #49 (line in Coconut source)

    else:  #49 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'FreeF'}, classdict=_coconut.locals())  #49 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #49 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
            if not _coconut_match_check_0:  #51 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], Pure)):  #51 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                    if TYPE_CHECKING:  #51 (line in Coconut source)
                        x = _coconut_sentinel  #51 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #51 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, Pure):  #51 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  #51 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #51 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                    _coconut_match_check_0 = True  #51 (line in Coconut source)
                    if _coconut_match_check_0:  #51 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #51 (line in Coconut source)
                            x = _coconut_match_set_name_x  #51 (line in Coconut source)

                if _coconut_match_check_0:  #51 (line in Coconut source)

                        return Pure(x)  #51 (line in Coconut source)

            if not _coconut_match_check_0:  #52 (line in Coconut source)
                if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], Free)):  #52 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                    _coconut_match_set_name_fx = _coconut_sentinel  #52 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #52 (line in Coconut source)
                    if TYPE_CHECKING:  #52 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                        fx = _coconut_sentinel  #52 (line in Coconut source)
                        func = _coconut_sentinel  #52 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #52 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #52 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Free):  #52 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Free, 'Free', 1)  #52 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_3  #52 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #52 (line in Coconut source)
                                _coconut_match_set_name_fx = _coconut_match_temp_4[0]  #52 (line in Coconut source)
                                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                    _coconut_match_check_0 = True  #52 (line in Coconut source)
                    if _coconut_match_check_0:  #52 (line in Coconut source)
                        if _coconut_match_set_name_fx is not _coconut_sentinel:  #52 (line in Coconut source)
                            fx = _coconut_match_set_name_fx  #52 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #52 (line in Coconut source)
                            func = _coconut_match_set_name_func  #52 (line in Coconut source)

                if _coconut_match_check_0:  #52 (line in Coconut source)

                        return Free(fmap(func, fx))  #52 (line in Coconut source)



            if _coconut_match_check_0 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args)  #49 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FreeF'))(_coconut_union_FreeF)  #40 (line in Coconut source)
class Pure(_coconut_union_FreeF, _coconut.typing.NamedTuple("Pure", [("x", 'T.Any')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('x',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        x: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #45 (line in Coconut source)
class Free(_coconut_union_FreeF, _coconut.typing.NamedTuple("Free", [("fx", 'T.Any')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('fx',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        fx: T.Any  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx',))  #46 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    FreeF = Pure | Free  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_FreeF.__union_variants__ = (Pure, Free)  #40 (line in Coconut source)
    _coconut_union_FreeF.__union__ = _coconut_union_FreeF  #40 (line in Coconut source)
    FreeF = _coconut_union_FreeF  #40 (line in Coconut source)

class FreeT(_coconut.collections.namedtuple("FreeT", ('action',)), Monadic[T.Any]):  #55 (line in Coconut source)
    """
    newtype FreeT f m a = FreeT {runFreeT :: m (FreeF f a (FreeT f m a))}
    """  #58 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('action',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    def __pure__(x: T.Any) -> FreeT:  #60 (line in Coconut source)
        return FreeT(pure(Pure(x)))  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> FreeT:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: FreeT(pure(Pure(func(a)))))  #62 (line in Coconut source)


    def __bind__(self, func: T.Any) -> FreeT:  #64 (line in Coconut source)
        return FreeT(Bind(self, func))  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __lift__(m: T.Any) -> FreeT:  #67 (line in Coconut source)
        return FreeT(fmap(Pure, m))  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __liftIO__(io: T.Any) -> FreeT:  #70 (line in Coconut source)
        return _coconut_tail_call_of(FreeT.__lift__)(liftIO(io))  #70 (line in Coconut source)


    def __repr__(self) -> str:  #72 (line in Coconut source)
        return "<FreeT>"  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

_nullFreeT: FreeT = FreeT(pure(Pure(None)))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def asFreeT(m: T.Any) -> FreeT:  #78 (line in Coconut source)
    """
    asFreeT :: FreeT f m a -> FreeT f m a
    -- resolves placeholders like pure(x) and lift(m) to FreeT
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullFreeT)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asFreeT)  #78 (line in Coconut source)


class _Conts(_coconut.collections.namedtuple("_Conts", ('conts',))):  #86 (line in Coconut source)
    """The rest of a program as one continuation (see Control.Monad.Free's)."""  #87 (line in Coconut source)


    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('conts',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

if TYPE_CHECKING:  #90 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #90 (line in Coconut source)



@_coconut_tco  #93 (line in Coconut source)
def _run(m: FreeT, conts: _Stack) -> T.Any:  #93 (line in Coconut source)
    while True:  #93 (line in Coconut source)
        _coconut_match_to_0 = m.action  #94 (line in Coconut source)
        _coconut_match_check_1 = False  #94 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #94 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            inner = _coconut_sentinel  #94 (line in Coconut source)
            cont = _coconut_sentinel  #94 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #94 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  #94 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #94 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_5[0]  #94 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_5[1]  #94 (line in Coconut source)
                _coconut_match_check_1 = True  #94 (line in Coconut source)
        if _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_set_name_inner is not _coconut_sentinel:  #94 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #94 (line in Coconut source)
            if _coconut_match_set_name_cont is not _coconut_sentinel:  #94 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #94 (line in Coconut source)
        if _coconut_match_check_1:  #94 (line in Coconut source)
            try:  #95 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #95 (line in Coconut source)
            except _coconut.NameError:  #95 (line in Coconut source)
                _coconut_tre_check_0 = False  #95 (line in Coconut source)
            if _coconut_tre_check_0:  #95 (line in Coconut source)
                (m, conts,) = (asFreeT(inner), (cont, conts),)  #95 (line in Coconut source)
                continue  #95 (line in Coconut source)
            else:  #95 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asFreeT(inner), (cont, conts))  #95 (line in Coconut source)

        if not conts:  #96 (line in Coconut source)
            return m.action  #97 (line in Coconut source)
        _coconut_match_to_1 = m.action  #98 (line in Coconut source)
        _coconut_match_check_2 = False  #98 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
        if TYPE_CHECKING:  #98 (line in Coconut source)
            x = _coconut_sentinel  #98 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, _PurePlaceholder):  #98 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_to_1, _PurePlaceholder, '_PurePlaceholder', 1)  #98 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #98 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Pure):  #98 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Pure, 'Pure', 1)  #98 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #98 (line in Coconut source)
                        _coconut_match_check_2 = True  #98 (line in Coconut source)
        if _coconut_match_check_2:  #98 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)
        if _coconut_match_check_2:  #98 (line in Coconut source)
            return _coconut_tail_call_of(_apply)(x, conts)  #99 (line in Coconut source)
        return _coconut_tail_call_of((bind))(m.action, _coconut_partial(_step, conts))  #100 (line in Coconut source)
        return None  #93 (line in Coconut source)


_coconut_recursive_func_0 = _run  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #93 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _step(conts: _Stack, step: FreeF) -> T.Any:  #103 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #103 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(conts: _Stack, step: FreeF) -> None:  #103 (line in Coconut source)
        if _coconut.isinstance(step, Pure) or _coconut.isinstance(step, Free):  #103 (line in Coconut source)
            pass  #103 (line in Coconut source)
        else:  #103 (line in Coconut source)
            _coconut.match_must_be_total(step)  #103 (line in Coconut source)

else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('2 conts, step', {"conts": '_Stack', "step": 'FreeF', "return": 'T.Any'})  #104 (line in Coconut source)
    def _step(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #103 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #103 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_3:  #105 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Pure)):  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
                if TYPE_CHECKING:  #105 (line in Coconut source)
                    conts = _coconut_sentinel  #105 (line in Coconut source)
                    x = _coconut_sentinel  #105 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conts" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_args[0]  #105 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Pure):  #105 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, Pure, 'Pure', 1)  #105 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_3 = True  #105 (line in Coconut source)
                if _coconut_match_check_3:  #105 (line in Coconut source)
                    if _coconut_match_set_name_conts is not _coconut_sentinel:  #105 (line in Coconut source)
                        conts = _coconut_match_set_name_conts  #105 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #105 (line in Coconut source)
                        x = _coconut_match_set_name_x  #105 (line in Coconut source)

            if _coconut_match_check_3:  #105 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(x, conts)  #105 (line in Coconut source)

        if not _coconut_match_check_3:  #106 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], Free)):  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                    conts = _coconut_sentinel  #106 (line in Coconut source)
                    fx = _coconut_sentinel  #106 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conts" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_args[0]  #106 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Free):  #106 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, Free, 'Free', 1)  #106 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_12[0]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_3 = True  #106 (line in Coconut source)
                if _coconut_match_check_3:  #106 (line in Coconut source)
                    if _coconut_match_set_name_conts is not _coconut_sentinel:  #106 (line in Coconut source)
                        conts = _coconut_match_set_name_conts  #106 (line in Coconut source)
                    if _coconut_match_set_name_fx is not _coconut_sentinel:  #106 (line in Coconut source)
                        fx = _coconut_match_set_name_fx  #106 (line in Coconut source)

            if _coconut_match_check_3:  #106 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Free(fmap(lambda sub: FreeT(Bind(sub, _Conts(conts))), fx)))  #106 (line in Coconut source)



        if _coconut_match_check_3 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step:', _coconut_match_args)  #103 (line in Coconut source)




if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _apply(x: T.Any, conts: _Stack) -> T.Any:  #109 (line in Coconut source)
        """Runs the continuations on the result x."""  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 x, conts', {"x": 'T.Any', "conts": '_Stack', "return": 'T.Any'})  #110 (line in Coconut source)
    def _apply(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """Runs the continuations on the result x."""  #109 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #109 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #109 (line in Coconut source)
        while True:  #109 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #109 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #109 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #109 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #109 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
            if not _coconut_match_check_4:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #112 (line in Coconut source)
                if TYPE_CHECKING:  #112 (line in Coconut source)
                    x = _coconut_sentinel  #112 (line in Coconut source)
                    conts = _coconut_sentinel  #112 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #112 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_14  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_4 = True  #112 (line in Coconut source)
                if _coconut_match_check_4:  #112 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #112 (line in Coconut source)
                        x = _coconut_match_set_name_x  #112 (line in Coconut source)
                    if _coconut_match_set_name_conts is not _coconut_sentinel:  #112 (line in Coconut source)
                        conts = _coconut_match_set_name_conts  #112 (line in Coconut source)
                if _coconut_match_check_4 and not (not conts):  #112 (line in Coconut source)
                    _coconut_match_check_4 = False  #112 (line in Coconut source)

                if _coconut_match_check_4:  #112 (line in Coconut source)

                        if TYPE_CHECKING:  #112 (line in Coconut source)
                            assert not conts  #112 (line in Coconut source)
                        return _coconut_tail_call_of(pure)(Pure(x))  #112 (line in Coconut source)

            if not _coconut_match_check_4:  #113 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #113 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                    _coconut_match_temp_15 = False  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #113 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #113 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #113 (line in Coconut source)
                    if TYPE_CHECKING:  #113 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #113 (line in Coconut source)
                        x = _coconut_sentinel  #113 (line in Coconut source)
                        inner = _coconut_sentinel  #113 (line in Coconut source)
                        rest = _coconut_sentinel  #113 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #113 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[1]  #113 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #113 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)  #113 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #113 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #113 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, _Conts):  #113 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, _Conts, '_Conts', 1)  #113 (line in Coconut source)
                                if _coconut_match_temp_18 is not None:  #113 (line in Coconut source)
                                    _coconut_match_set_name_inner = _coconut_match_temp_18[0]  #113 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                        _coconut_match_check_4 = True  #113 (line in Coconut source)
                    if _coconut_match_check_4:  #113 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #113 (line in Coconut source)
                            x = _coconut_match_set_name_x  #113 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #113 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #113 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #113 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #113 (line in Coconut source)
                    if _coconut_match_check_4 and not (not inner):  #113 (line in Coconut source)
                        _coconut_match_check_4 = False  #113 (line in Coconut source)
                    if _coconut_match_check_4 and (_coconut_match_temp_15):  #113 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

                if _coconut_match_check_4:  #113 (line in Coconut source)

                        if TYPE_CHECKING:  #113 (line in Coconut source)
                            assert not inner  #113 (line in Coconut source)
                        try:  #113 (line in Coconut source)
                            _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #113 (line in Coconut source)
                        except _coconut.NameError:  #113 (line in Coconut source)
                            _coconut_tre_check_0 = False  #113 (line in Coconut source)
                        if _coconut_tre_check_0:  #113 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, rest)  #113 (line in Coconut source)
                            continue  #113 (line in Coconut source)
                        else:  #113 (line in Coconut source)
                            return _coconut_tail_call_of(_apply)(x, rest)  #113 (line in Coconut source)


            if not _coconut_match_check_4:  #114 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #114 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
                    _coconut_match_temp_19 = False  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #114 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #114 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #114 (line in Coconut source)
                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                        x = _coconut_sentinel  #114 (line in Coconut source)
                        inner = _coconut_sentinel  #114 (line in Coconut source)
                        rest = _coconut_sentinel  #114 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #114 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[1]  #114 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_20, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #114 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)  #114 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20[0]  #114 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_20[1]  #114 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_21, _Conts):  #114 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, _Conts, '_Conts', 1)  #114 (line in Coconut source)
                                if _coconut_match_temp_22 is not None:  #114 (line in Coconut source)
                                    _coconut_match_set_name_inner = _coconut_match_temp_22[0]  #114 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                        _coconut_match_check_4 = True  #114 (line in Coconut source)
                    if _coconut_match_check_4:  #114 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #114 (line in Coconut source)
                            x = _coconut_match_set_name_x  #114 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #114 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #114 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #114 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #114 (line in Coconut source)
                    if _coconut_match_check_4 and (_coconut_match_temp_19):  #114 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                if _coconut_match_check_4:  #114 (line in Coconut source)

                        try:  #114 (line in Coconut source)
                            _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #114 (line in Coconut source)
                        except _coconut.NameError:  #114 (line in Coconut source)
                            _coconut_tre_check_0 = False  #114 (line in Coconut source)
                        if _coconut_tre_check_0:  #114 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, (inner[0], (_Conts(inner[1]), rest)))  #114 (line in Coconut source)
                            continue  #114 (line in Coconut source)
                        else:  #114 (line in Coconut source)
                            return _coconut_tail_call_of(_apply)(x, (inner[0], (_Conts(inner[1]), rest)))  #114 (line in Coconut source)


            if not _coconut_match_check_4:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    x = _coconut_sentinel  #115 (line in Coconut source)
                    conts = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #115 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_24  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_4 = True  #115 (line in Coconut source)
                if _coconut_match_check_4:  #115 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #115 (line in Coconut source)
                        x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    if _coconut_match_set_name_conts is not _coconut_sentinel:  #115 (line in Coconut source)
                        conts = _coconut_match_set_name_conts  #115 (line in Coconut source)

                if _coconut_match_check_4:  #115 (line in Coconut source)

                        return _coconut_tail_call_of(_run)(asFreeT(conts[0](x)), conts[1])  #115 (line in Coconut source)



            if _coconut_match_check_4 is False:  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _apply:', _coconut_match_args)  #109 (line in Coconut source)
            return None  #109 (line in Coconut source)

    _coconut_recursive_func_1 = _apply  #109 (line in Coconut source)



@_coconut_tco  #118 (line in Coconut source)
def runFreeT(m: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    runFreeT :: FreeT f m a -> m (FreeF f a (FreeT f m a))
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asFreeT(m), ())  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFreeT)  #118 (line in Coconut source)


def wrap(fx: T.Any) -> FreeT:  #125 (line in Coconut source)
    """
    wrap :: MonadFree f m => f (m a) -> m a
    -- the program that runs fx, whose fields hold the rest of it (this
    --  one makes a FreeT, and Control.Monad.Free's a FreeMonad)
    """  #130 (line in Coconut source)
    return FreeT(pure(Free(fx)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #125 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def liftF(fx: T.Any) -> FreeT:  #134 (line in Coconut source)
    """
    liftF :: (Functor f, MonadFree f m) => f a -> m a
    -- the program of the one instruction fx
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(wrap)(fmap(FreeT.__pure__, fx))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #134 (line in Coconut source)


def _later(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], FreeT]):  #142 (line in Coconut source)
    """func, giving a program that only calls it once it runs (so that a long program isn't rewritten all at once)."""  #143 (line in Coconut source)
    return lambda x: FreeT.__pure__(x).__bind__(func)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #142 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _fold_step(on_pure: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #147 (line in Coconut source)
    """runFreeT(m) >>= on_pure for a result, or on_free for an instruction."""  #148 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runFreeT(m), (lambda step: on_pure(step.x) if (isinstance)(step, Pure) else on_free(step.fx)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def iterT(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #152 (line in Coconut source)
    """
    iterT :: (Functor f, Monad m) => (f (m a) -> m a) -> FreeT f m a -> m a
    -- interprets the program in m with an algebra whose instruction
    --  fields hold the actions for the rest of the program
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(pure, _coconut_base_compose(_coconut_partial(fmap, _coconut_partial(_suspended, _coconut_partial(iterT, alg))), (alg, 0, False)), m)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterT)  #152 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _suspended(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #161 (line in Coconut source)
    """func(x), as an action that only calls func once it runs in some monad."""  #162 (line in Coconut source)
    return _coconut_tail_call_of(Deferred)(pure(x), _coconut_complex_partial(bind, {1: func}, 2, ()))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_suspended)  #161 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _over(step_action: T.Any, on_pure: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #166 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lift(step_action), (lambda step: on_pure(step.x) if (isinstance)(step, Pure) else on_free(step.fx)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #166 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def iterTM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #170 (line in Coconut source)
    """
    iterTM :: (Functor f, Monad m, MonadTrans t, Monad (t m)) => (f (t m a) -> t m a) -> FreeT f m a -> t m a
    -- iterT, but into another transformer of m
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, _coconut_base_compose(_coconut_partial(fmap, _coconut_partial(_suspended, _coconut_partial(iterTM, alg))), (alg, 0, False)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterTM)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def foldFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    foldFreeT :: (MonadTrans t, Monad (t m), Monad m) => (forall n x. Monad n => f x -> t n x) -> FreeT f m a -> t m a
    -- interprets each instruction in another transformer of m with nat
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, lambda fx: (bind)(nat(fx), _coconut_partial(foldFreeT, nat)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFreeT)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def retractT(m: T.Any) -> T.Any:  #186 (line in Coconut source)
    """
    retractT :: (MonadTrans t, Monad (t m), Monad m) => FreeT (t m) m a -> t m a
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(foldFreeT)(ident, m)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractT)  #186 (line in Coconut source)


def hoistFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #193 (line in Coconut source)
    """
    hoistFreeT :: (Functor m, Functor f) => (forall a. m a -> n a) -> FreeT f m b -> FreeT f n b
    -- changes the monad that the program runs in
    """  #197 (line in Coconut source)
    return FreeT(nat((fmap)(_coconut_partial(fmap, _later(_coconut_partial(hoistFreeT, nat))), runFreeT(m))))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFreeT)  #193 (line in Coconut source)


def transFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #201 (line in Coconut source)
    """
    transFreeT :: (Monad m, Functor g) => (forall a. f a -> g a) -> FreeT f m b -> FreeT g m b
    -- translates every instruction with nat
    """  #205 (line in Coconut source)
    return FreeT(_fold_step(_coconut_base_compose(Pure, (pure, 0, False)), lambda fx: pure(Free(fmap(_later(_coconut_partial(transFreeT, nat)), nat(fx)))), m))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transFreeT)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def joinFreeT(m: T.Any) -> T.Any:  #209 (line in Coconut source)
    """
    joinFreeT :: (Monad m, Traversable f) => FreeT f m a -> m (Free f a)
    -- runs all of m's effects first, leaving a plain free monad
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(_coconut_base_compose(_F.Pure, (pure, 0, False)), lambda fx: fmap(_F.Free, traverse(joinFreeT, fx)), m)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinFreeT)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def toFreeT(m: T.Any) -> FreeT:  #217 (line in Coconut source)
    """
    toFreeT :: (Functor f, Monad m) => Free f a -> FreeT f m a
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of((either))(_coconut_forward_compose(_coconut_partial(fmap, _later(toFreeT)), wrap), FreeT.__pure__, _F.resume(m))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFreeT)  #217 (line in Coconut source)


def cutoff(n: int, m: T.Any) -> FreeT:  #224 (line in Coconut source)
    """
    cutoff :: (Functor f, Monad m) => Integer -> FreeT f m a -> FreeT f m (Maybe a)
    -- m's result, or Nothing if it needs more than n instructions
    """  #228 (line in Coconut source)
    return FreeT(pure(Pure(nothing)) if n <= 0 else _fold_step(_coconut_base_compose(Just, (Pure, 0, False), (pure, 0, False)), lambda fx: pure(Free(fmap(_later(_coconut_partial(cutoff, n - 1)), fx))), m))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #224 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def partialIterT(n: int, nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #235 (line in Coconut source)
    """
    partialIterT :: Monad m => Integer -> (forall a. f a -> m a) -> FreeT f m b -> FreeT f m b
    -- interprets the first n instructions with nat, and leaves the rest
    """  #239 (line in Coconut source)
    if n <= 0:  #240 (line in Coconut source)
        return _coconut_tail_call_of(asFreeT)(m)  #240 (line in Coconut source)
    return FreeT(_fold_step(_coconut_base_compose(Pure, (pure, 0, False)), lambda fx: _coconut_base_compose((bind)(nat(fx), _coconut_partial(partialIterT, n - 1, nat)), (runFreeT, 0, False)), m))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partialIterT)  #235 (line in Coconut source)


def intersperseT(fx: T.Any, m: T.Any) -> FreeT:  #245 (line in Coconut source)
    """
    intersperseT :: (Monad m, Functor f) => f a -> FreeT f m b -> FreeT f m b
    -- runs the instruction fx between every two instructions of m
    """  #249 (line in Coconut source)
    return FreeT(_fold_step(_coconut_base_compose(Pure, (pure, 0, False)), lambda step: pure(Free(fmap(_later(_coconut_partial(iterTM, _coconut_partial(_with_instruction, fx))), step))), m))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperseT)  #245 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _with_instruction(fx: T.Any, rest: T.Any) -> FreeT:  #255 (line in Coconut source)
    """The program wrap(rest), after the instruction fx."""  #256 (line in Coconut source)
    return _coconut_tail_call_of(wrap)(fmapConst(wrap(rest), fx))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_instruction)  #255 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def intercalateT(sep: T.Any, m: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    intercalateT :: (Monad m, MonadTrans t, Monad (t m)) => t m a -> FreeT (t m) m b -> t m b
    -- runs m's instructions as actions, with sep between every two
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, lambda fx: (bind)(fx, _coconut_lambda_partial(iterTM, lambda rest: (bind)(sep, (lambda _: join(rest))))))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalateT)  #260 (line in Coconut source)


__all__ = ["FreeF", "Pure", "Free", "FreeT", "asFreeT", "runFreeT", "wrap", "liftF", "iterT", "iterTM", "foldFreeT", "retractT", "hoistFreeT", "transFreeT", "joinFreeT", "toFreeT", "cutoff", "partialIterT", "intersperseT", "intercalateT"]  #268 (line in Coconut source)
