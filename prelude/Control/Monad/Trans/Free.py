#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xca95ec58

# Compiled with Coconut version 3.4.0-post_dev35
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
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from prelude.base.classes import asActionOf  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.classes import DeferredBind  #22 (line in Coconut source)
from prelude.base.classes import Pure as _PurePlaceholder  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #36 (line in Coconut source)
from prelude.base.trampoline import Bind  #37 (line in Coconut source)
import prelude.Control.Monad.Free as _F  #38 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #39 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #39 (line in Coconut source)


class _coconut_union_FreeF(_coconut.union_base):  #42 (line in Coconut source)
    """
    data FreeF f a b = Pure a | Free (f b)
    -- the base functor of Free: a finished program, or an instruction
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pure], _coconut.typing.Type[Free]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FreeF]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Free')  #42 (line in Coconut source)

    if TYPE_CHECKING:  #51 (line in Coconut source)
        def __fmap__(self: FreeF, func: _coconut.typing.Callable[[T.Any], T.Any]) -> FreeF:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #51 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: FreeF, func: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Free):  #51 (line in Coconut source)
                pass  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                _coconut.match_must_be_total(self)  #51 (line in Coconut source)

    else:  #51 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'FreeF'}, classdict=_coconut.locals())  #51 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #53 (line in Coconut source)
                    x = _coconut_sentinel  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Pure):  #53 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Pure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  #53 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    x = _coconut_match_set_name_x  #53 (line in Coconut source)

                    return Pure(x)  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                    _coconut_match_set_name_fx = _coconut_sentinel  #54 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #54 (line in Coconut source)
                    fx = _coconut_sentinel  #54 (line in Coconut source)
                    func = _coconut_sentinel  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Free):  #54 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Free and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Free, 'Free', 1)  #54 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #54 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_4[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #54 (line in Coconut source)
                    func = _coconut_match_set_name_func  #54 (line in Coconut source)

                    return Free(fmap(func, fx))  #54 (line in Coconut source)



            if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FreeF'))(_coconut_union_FreeF)  #42 (line in Coconut source)
class Pure(_coconut_union_FreeF, _coconut.typing.NamedTuple("Pure", [("x", 'T.Any')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('x',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        x: T.Any  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #47 (line in Coconut source)
class Free(_coconut_union_FreeF, _coconut.typing.NamedTuple("Free", [("fx", 'T.Any')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('fx',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        fx: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx',))  #48 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    FreeF = Pure | Free  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_FreeF.__union_variants__ = (Pure, Free)  #42 (line in Coconut source)
    _coconut_union_FreeF.__union__ = _coconut_union_FreeF  #42 (line in Coconut source)
    FreeF = _coconut_union_FreeF  #42 (line in Coconut source)

_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields_FreeT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('action',)  #57 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'FreeT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def action(self) -> 'T.Any':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields_FreeT(_coconut.typing.NamedTuple("FreeT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class FreeT(_coconut_data_fields_FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #57 (line in Coconut source)
    """
    newtype FreeT f m a = FreeT {runFreeT :: m (FreeF f a (FreeT f m a))}
    """  #60 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('action',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        action: T.Any  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

    @staticmethod  #61 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> FreeT[T.Any, T.Any, _coconut_typevar_B_0]:  #62 (line in Coconut source)
        return FreeT(pure(Pure(x)))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: FreeT(pure(Pure(func(a)))))  #64 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #66 (line in Coconut source)
        return FreeT(Bind(self, func))  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __lift__(m: T.Any) -> FreeT:  #69 (line in Coconut source)
        return FreeT(fmap(Pure, m))  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def __liftIO__(io: T.Any) -> FreeT:  #72 (line in Coconut source)
        return _coconut_tail_call_of(FreeT.__lift__)(liftIO(io))  #72 (line in Coconut source)


    def __repr__(self) -> str:  #74 (line in Coconut source)
        return "<FreeT>"  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #74 (line in Coconut source)

_nullFreeT: FreeT = FreeT(pure(Pure(None)))  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def asFreeT(m: T.Any) -> FreeT:  #80 (line in Coconut source)
    """
    asFreeT :: FreeT f m a -> FreeT f m a
    -- resolves placeholders like pure(x) and lift(m) to FreeT
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullFreeT)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asFreeT)  #80 (line in Coconut source)


class _Conts(_coconut.collections.namedtuple("_Conts", ('conts',))):  #88 (line in Coconut source)
    """The rest of a program as one continuation (see Control.Monad.Free's)."""  #89 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('conts',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

if TYPE_CHECKING:  #92 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #92 (line in Coconut source)



@_coconut_tco  #95 (line in Coconut source)
def _run(m: FreeT, conts: _Stack) -> T.Any:  #95 (line in Coconut source)
    while True:  #95 (line in Coconut source)
        _coconut_match_to_0 = m.action  #96 (line in Coconut source)
        _coconut_match_check_1 = False  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #96 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #96 (line in Coconut source)
            inner = _coconut_sentinel  #96 (line in Coconut source)
            cont = _coconut_sentinel  #96 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #96 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #96 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #96 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_5[0]  #96 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_5[1]  #96 (line in Coconut source)
                _coconut_match_check_1 = True  #96 (line in Coconut source)
        if _coconut_match_check_1:  #96 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #96 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #96 (line in Coconut source)
        if _coconut_match_check_1:  #96 (line in Coconut source)
            try:  #97 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #97 (line in Coconut source)
            except _coconut.NameError:  #97 (line in Coconut source)
                _coconut_tre_check_0 = False  #97 (line in Coconut source)
            if _coconut_tre_check_0:  #97 (line in Coconut source)
                (m, conts,) = (asFreeT(inner), (cont, conts),)  #97 (line in Coconut source)
                continue  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asFreeT(inner), (cont, conts))  #97 (line in Coconut source)

        elif TYPE_CHECKING:  #97 (line in Coconut source)
            try: assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #97 (line in Coconut source)
            finally: pass  #97 (line in Coconut source)
        if not conts:  #98 (line in Coconut source)
            return m.action  #99 (line in Coconut source)
        _coconut_match_to_1 = m.action  #100 (line in Coconut source)
        _coconut_match_check_2 = False  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
            x = _coconut_sentinel  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, _PurePlaceholder):  #100 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_to_1, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #100 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Pure):  #100 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Pure and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Pure, 'Pure', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #100 (line in Coconut source)
                        _coconut_match_check_2 = True  #100 (line in Coconut source)
        if _coconut_match_check_2:  #100 (line in Coconut source)
            x = _coconut_match_set_name_x  #100 (line in Coconut source)
        if _coconut_match_check_2:  #100 (line in Coconut source)
            return _coconut_tail_call_of(_apply)(x, conts)  #101 (line in Coconut source)
        return _coconut_tail_call_of((bind))(m.action, _coconut_partial(_step, conts))  #102 (line in Coconut source)
        return None  #95 (line in Coconut source)


_coconut_recursive_func_0 = _run  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #95 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _step(conts: _Stack, step: FreeF) -> T.Any:  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(conts: _Stack, step: FreeF) -> None:  #105 (line in Coconut source)
        if _coconut.isinstance(step, Pure) or _coconut.isinstance(step, Free):  #105 (line in Coconut source)
            pass  #105 (line in Coconut source)
        else:  #105 (line in Coconut source)
            _coconut.match_must_be_total(step)  #105 (line in Coconut source)

else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('2 conts, step', {"conts": '_Stack', "step": 'FreeF', "return": 'T.Any'})  #106 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #105 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_3:  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                conts = _coconut_sentinel  #107 (line in Coconut source)
                x = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conts" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Pure):  #107 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Pure and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Pure, 'Pure', 1)  #107 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_3 = True  #107 (line in Coconut source)
            if _coconut_match_check_3:  #107 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(x, conts)  #107 (line in Coconut source)

        if not _coconut_match_check_3:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #108 (line in Coconut source)
                conts = _coconut_sentinel  #108 (line in Coconut source)
                fx = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conts" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Free):  #108 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Free and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Free, 'Free', 1)  #108 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_12[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_3 = True  #108 (line in Coconut source)
            if _coconut_match_check_3:  #108 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #108 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #108 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Free(fmap(lambda sub: FreeT(Bind(sub, _Conts(conts))), fx)))  #108 (line in Coconut source)



        if _coconut_match_check_3 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step:', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _apply(x: T.Any, conts: _Stack) -> T.Any:  #111 (line in Coconut source)
        """Runs the continuations on the result x."""  #111 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 x, conts', {"x": 'T.Any', "conts": '_Stack', "return": 'T.Any'})  #112 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """Runs the continuations on the result x."""  #111 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #111 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #111 (line in Coconut source)
        while True:  #111 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #111 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #111 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
            if not _coconut_match_check_4:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #114 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_sentinel  #114 (line in Coconut source)
                    x = _coconut_sentinel  #114 (line in Coconut source)
                    conts = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #114 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_14  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_4 = True  #114 (line in Coconut source)
                if _coconut_match_check_4:  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #114 (line in Coconut source)
                    if not conts:  #114 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(Pure(x))  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        _coconut_match_check_4 = False  #114 (line in Coconut source)

            if not _coconut_match_check_4:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #115 (line in Coconut source)
                    x = _coconut_sentinel  #115 (line in Coconut source)
                    inner = _coconut_sentinel  #115 (line in Coconut source)
                    rest = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #115 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_15[1]  #115 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, _Conts):  #115 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Conts and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, _Conts, '_Conts', 1)  #115 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #115 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_17[0]  #115 (line in Coconut source)
                                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                    _coconut_match_check_4 = True  #115 (line in Coconut source)
                if _coconut_match_check_4:  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #115 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #115 (line in Coconut source)
                    if not inner:  #115 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #115 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                        try:  #115 (line in Coconut source)
                            _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #115 (line in Coconut source)
                        except _coconut.NameError:  #115 (line in Coconut source)
                            _coconut_tre_check_0 = False  #115 (line in Coconut source)
                        if _coconut_tre_check_0:  #115 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, rest)  #115 (line in Coconut source)
                            continue  #115 (line in Coconut source)
                        else:  #115 (line in Coconut source)
                            return _coconut_tail_call_of(_apply)(x, rest)  #115 (line in Coconut source)

                    else:  #115 (line in Coconut source)
                        _coconut_match_check_4 = False  #115 (line in Coconut source)

            if not _coconut_match_check_4:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #116 (line in Coconut source)
                    x = _coconut_sentinel  #116 (line in Coconut source)
                    inner = _coconut_sentinel  #116 (line in Coconut source)
                    rest = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #116 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #116 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, _Conts):  #116 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Conts and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, _Conts, '_Conts', 1)  #116 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #116 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_20[0]  #116 (line in Coconut source)
                                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                    _coconut_match_check_4 = True  #116 (line in Coconut source)
                if _coconut_match_check_4:  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #116 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #116 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    try:  #116 (line in Coconut source)
                        _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #116 (line in Coconut source)
                    except _coconut.NameError:  #116 (line in Coconut source)
                        _coconut_tre_check_0 = False  #116 (line in Coconut source)
                    if _coconut_tre_check_0:  #116 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, (inner[0], (_Conts(inner[1]), rest)))  #116 (line in Coconut source)
                        continue  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        return _coconut_tail_call_of(_apply)(x, (inner[0], (_Conts(inner[1]), rest)))  #116 (line in Coconut source)


            if not _coconut_match_check_4:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #117 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_sentinel  #117 (line in Coconut source)
                    x = _coconut_sentinel  #117 (line in Coconut source)
                    conts = _coconut_sentinel  #117 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #117 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_22  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_4 = True  #117 (line in Coconut source)
                if _coconut_match_check_4:  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #117 (line in Coconut source)

                    return _coconut_tail_call_of(_run)(asFreeT(conts[0](x)), conts[1])  #117 (line in Coconut source)



            if _coconut_match_check_4 is False:  #111 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _apply:', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
            return None  #111 (line in Coconut source)

    _coconut_recursive_func_1 = _apply  #111 (line in Coconut source)



@_coconut_tco  #120 (line in Coconut source)
def runFreeT(m: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    runFreeT :: FreeT f m a -> m (FreeF f a (FreeT f m a))
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asFreeT(m), ())  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFreeT)  #120 (line in Coconut source)


def wrap(fx: T.Any) -> FreeT:  #127 (line in Coconut source)
    """
    wrap :: MonadFree f m => f (m a) -> m a
    -- the program that runs fx, whose fields hold the rest of it (this
    --  one makes a FreeT, and Control.Monad.Free's a FreeMonad)
    """  #132 (line in Coconut source)
    return FreeT(pure(Free(fx)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #127 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def liftF(fx: T.Any) -> FreeT:  #136 (line in Coconut source)
    """
    liftF :: (Functor f, MonadFree f m) => f a -> m a
    -- the program of the one instruction fx
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(wrap)(fmap(FreeT.__pure__, fx))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #136 (line in Coconut source)


def _later(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], FreeT]):  #144 (line in Coconut source)
    """func, giving a program that only calls it once it runs (so that a long program isn't rewritten all at once)."""  #145 (line in Coconut source)
    return lambda x: FreeT.__pure__(x).__bind__(func)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #144 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _fold_step(on_pure: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #149 (line in Coconut source)
    """runFreeT(m) >>= on_pure for a result, or on_free for an instruction."""  #150 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runFreeT(m), (lambda step: on_pure(step.x) if (isinstance)(step, Pure) else on_free(step.fx)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #149 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def iterT(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #154 (line in Coconut source)
    """
    iterT :: (Functor f, Monad m) => (f (m a) -> m a) -> FreeT f m a -> m a
    -- interprets the program in m with an algebra whose instruction
    --  fields hold the actions for the rest of the program
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(pure, _coconut_base_compose(_coconut_partial(fmap, _coconut_partial(_suspended, _coconut_partial(iterT, alg))), (alg, 0, False)), m)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterT)  #154 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _suspended(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #163 (line in Coconut source)
    """func(x), as an action that only calls func once it runs in some monad."""  #164 (line in Coconut source)
    return _coconut_tail_call_of(DeferredBind)(pure(x), func)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_suspended)  #163 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _over(step_action: T.Any, on_pure: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #168 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lift(step_action), (lambda step: on_pure(step.x) if (isinstance)(step, Pure) else on_free(step.fx)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #168 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def iterTM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #172 (line in Coconut source)
    """
    iterTM :: (Functor f, Monad m, MonadTrans t, Monad (t m)) => (f (t m a) -> t m a) -> FreeT f m a -> t m a
    -- iterT, but into another transformer of m
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, _coconut_base_compose(_coconut_partial(fmap, _coconut_partial(_suspended, _coconut_partial(iterTM, alg))), (alg, 0, False)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterTM)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def foldFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #180 (line in Coconut source)
    """
    foldFreeT :: (MonadTrans t, Monad (t m), Monad m) => (forall n x. Monad n => f x -> t n x) -> FreeT f m a -> t m a
    -- interprets each instruction in another transformer of m with nat
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, lambda fx: (bind)(nat(fx), _coconut_partial(foldFreeT, nat)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFreeT)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def retractT(m: T.Any) -> T.Any:  #188 (line in Coconut source)
    """
    retractT :: (MonadTrans t, Monad (t m), Monad m) => FreeT (t m) m a -> t m a
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(foldFreeT)(ident, m)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractT)  #188 (line in Coconut source)


def hoistFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #195 (line in Coconut source)
    """
    hoistFreeT :: (Functor m, Functor f) => (forall a. m a -> n a) -> FreeT f m b -> FreeT f n b
    -- changes the monad that the program runs in
    """  #199 (line in Coconut source)
    return FreeT(nat((fmap)(_coconut_partial(fmap, _later(_coconut_partial(hoistFreeT, nat))), runFreeT(m))))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFreeT)  #195 (line in Coconut source)


def transFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #203 (line in Coconut source)
    """
    transFreeT :: (Monad m, Functor g) => (forall a. f a -> g a) -> FreeT f m b -> FreeT g m b
    -- translates every instruction with nat
    """  #207 (line in Coconut source)
    return FreeT(_fold_step(_coconut_base_compose(Pure, (pure, 0, False)), lambda fx: pure(Free(fmap(_later(_coconut_partial(transFreeT, nat)), nat(fx)))), m))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transFreeT)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def joinFreeT(m: T.Any) -> T.Any:  #211 (line in Coconut source)
    """
    joinFreeT :: (Monad m, Traversable f) => FreeT f m a -> m (Free f a)
    -- runs all of m's effects first, leaving a plain free monad
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(_coconut_base_compose(_F.Pure, (pure, 0, False)), lambda fx: fmap(_F.Free, traverse(joinFreeT, fx)), m)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinFreeT)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def toFreeT(m: T.Any) -> FreeT:  #219 (line in Coconut source)
    """
    toFreeT :: (Functor f, Monad m) => Free f a -> FreeT f m a
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of((either))(_coconut_forward_compose(_coconut_partial(fmap, _later(toFreeT)), wrap), FreeT.__pure__, _F.resume(m))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFreeT)  #219 (line in Coconut source)


def cutoff(n: int, m: T.Any) -> FreeT:  #226 (line in Coconut source)
    """
    cutoff :: (Functor f, Monad m) => Integer -> FreeT f m a -> FreeT f m (Maybe a)
    -- m's result, or Nothing if it needs more than n instructions
    """  #230 (line in Coconut source)
    return FreeT(  #231 (line in Coconut source)
        pure(Pure(nothing)) if n <= 0  #232 (line in Coconut source)
        else _fold_step(_coconut_base_compose(Just, (Pure, 0, False), (pure, 0, False)), lambda fx: pure(Free(fmap(_later(_coconut_partial(cutoff, n - 1)), fx))), m))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #226 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def partialIterT(n: int, nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #237 (line in Coconut source)
    """
    partialIterT :: Monad m => Integer -> (forall a. f a -> m a) -> FreeT f m b -> FreeT f m b
    -- interprets the first n instructions with nat, and leaves the rest
    """  #241 (line in Coconut source)
    if n <= 0:  #242 (line in Coconut source)
        return _coconut_tail_call_of(asFreeT)(m)  #242 (line in Coconut source)
    return FreeT(  #242 (line in Coconut source)
        _fold_step(_coconut_base_compose(Pure, (pure, 0, False)), lambda fx: _coconut_base_compose((bind)(nat(fx), _coconut_partial(partialIterT, n - 1, nat)), (runFreeT, 0, False)), m))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partialIterT)  #237 (line in Coconut source)


def intersperseT(fx: T.Any, m: T.Any) -> FreeT:  #247 (line in Coconut source)
    """
    intersperseT :: (Monad m, Functor f) => f a -> FreeT f m b -> FreeT f m b
    -- runs the instruction fx between every two instructions of m
    """  #251 (line in Coconut source)
    return FreeT(_fold_step(  #252 (line in Coconut source)
        _coconut_base_compose(Pure, (pure, 0, False)), lambda step: pure(Free(fmap(_later(_coconut_partial(iterTM, _coconut_partial(_with_instruction, fx))), step))), m))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperseT)  #247 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def _with_instruction(fx: T.Any, rest: T.Any) -> FreeT:  #257 (line in Coconut source)
    """The program wrap(rest), after the instruction fx."""  #258 (line in Coconut source)
    return _coconut_tail_call_of(wrap)(fmapConst(wrap(rest), fx))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_instruction)  #257 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def intercalateT(sep: T.Any, m: T.Any) -> T.Any:  #262 (line in Coconut source)
    """
    intercalateT :: (Monad m, MonadTrans t, Monad (t m)) => t m a -> FreeT (t m) m b -> t m b
    -- runs m's instructions as actions, with sep between every two
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, lambda fx: (bind)(fx, _coconut_lambda_partial(iterTM, lambda rest: (bind)(sep, (lambda _: join(rest))))))  #267 (line in Coconut source)


# For FreeT over Identity (Haskell's Free f, from this module):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalateT)  #262 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def runFree(m: T.Any) -> FreeF:  #273 (line in Coconut source)
    """
    runFree :: Free f a -> FreeF f a (Free f a)
    -- the next step of a program that hasn't got any actions of another monad
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(runFreeT(m), Identity(None)))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFree)  #273 (line in Coconut source)


def free(step: FreeF) -> FreeT:  #281 (line in Coconut source)
    """
    free :: FreeF f a (Free f a) -> Free f a
    """  #284 (line in Coconut source)
    return FreeT(Identity(step))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(free)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #288 (line in Coconut source)
    """
    retract :: Monad f => Free f a -> f a
    -- runs a program whose instructions are themselves actions of a monad
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_retract_step)(runFree(m))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #288 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _retract_step(step: FreeF) -> T.Any:  #296 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #296 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(step: FreeF) -> None:  #296 (line in Coconut source)
        if _coconut.isinstance(step, Pure) or _coconut.isinstance(step, Free):  #296 (line in Coconut source)
            pass  #296 (line in Coconut source)
        else:  #296 (line in Coconut source)
            _coconut.match_must_be_total(step)  #296 (line in Coconut source)

else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('1 step', {"step": 'FreeF', "return": 'T.Any'})  #297 (line in Coconut source)
    def _retract_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #296 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_5:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #298 (line in Coconut source)
                x = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Pure):  #298 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Pure and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, Pure, 'Pure', 1)  #298 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #298 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_5 = True  #298 (line in Coconut source)
            if _coconut_match_check_5:  #298 (line in Coconut source)
                x = _coconut_match_set_name_x  #298 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #298 (line in Coconut source)

        if not _coconut_match_check_5:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #299 (line in Coconut source)
                fx = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Free):  #299 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Free and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Free, 'Free', 1)  #299 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #299 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_26[0]  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_5 = True  #299 (line in Coconut source)
            if _coconut_match_check_5:  #299 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #299 (line in Coconut source)

                return _coconut_tail_call_of((bind))(fx, retract)  #299 (line in Coconut source)



        if _coconut_match_check_5 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _retract_step:', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




@_coconut_tco  #302 (line in Coconut source)
def iter(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #302 (line in Coconut source)
    """
    iter :: Functor f => (f a -> a) -> Free f a -> a
    -- folds the program with an algebra whose instruction fields hold the
    --  results of the rest of the program
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(_iter_step)(alg, runFree(m))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #302 (line in Coconut source)


if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def _iter_step(alg: _coconut.typing.Callable[[T.Any], T.Any], step: FreeF) -> T.Any:  #311 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #311 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(alg: _coconut.typing.Callable[[T.Any], T.Any], step: FreeF) -> None:  #311 (line in Coconut source)
        if _coconut.isinstance(step, Pure) or _coconut.isinstance(step, Free):  #311 (line in Coconut source)
            pass  #311 (line in Coconut source)
        else:  #311 (line in Coconut source)
            _coconut.match_must_be_total(step)  #311 (line in Coconut source)

else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('2 alg, step', {"alg": '_coconut.typing.Callable[[T.Any], T.Any]', "step": 'FreeF', "return": 'T.Any'})  #312 (line in Coconut source)
    def _iter_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #311 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        if not _coconut_match_check_6:  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #313 (line in Coconut source)
                x = _coconut_sentinel  #313 (line in Coconut source)
            if _coconut_match_args_len == 2:  #313 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Pure):  #313 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Pure and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Pure, 'Pure', 1)  #313 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_6 = True  #313 (line in Coconut source)
            if _coconut_match_check_6:  #313 (line in Coconut source)
                x = _coconut_match_set_name_x  #313 (line in Coconut source)

                return x  #313 (line in Coconut source)

        if not _coconut_match_check_6:  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #314 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_sentinel  #314 (line in Coconut source)
                _coconut_match_set_name_fx = _coconut_sentinel  #314 (line in Coconut source)
                alg = _coconut_sentinel  #314 (line in Coconut source)
                fx = _coconut_sentinel  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("alg" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Free):  #314 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Free and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Free, 'Free', 1)  #314 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_30[0]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_6 = True  #314 (line in Coconut source)
            if _coconut_match_check_6:  #314 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #314 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #314 (line in Coconut source)

                return _coconut_tail_call_of(alg)(fmap(_coconut_partial(iter, alg), fx))  #314 (line in Coconut source)



        if _coconut_match_check_6 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _iter_step:', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




@_coconut_tco  #317 (line in Coconut source)
def iterM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #317 (line in Coconut source)
    """
    iterM :: (Functor f, Monad m) => (f (m a) -> m a) -> Free f a -> m a
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(iterT)(alg, hoistFreeT(_coconut_base_compose(runIdentity, (pure, 0, False)), m))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #317 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "FreeF",  #325 (line in Coconut source)
    "Pure",  #326 (line in Coconut source)
    "Free",  #327 (line in Coconut source)
    "FreeT",  #328 (line in Coconut source)
    "asFreeT",  #329 (line in Coconut source)
    "runFreeT",  #330 (line in Coconut source)
    "wrap",  #331 (line in Coconut source)
    "liftF",  #332 (line in Coconut source)
    "iterT",  #333 (line in Coconut source)
    "iterTM",  #334 (line in Coconut source)
    "foldFreeT",  #335 (line in Coconut source)
    "retractT",  #336 (line in Coconut source)
    "hoistFreeT",  #337 (line in Coconut source)
    "transFreeT",  #338 (line in Coconut source)
    "joinFreeT",  #339 (line in Coconut source)
    "toFreeT",  #340 (line in Coconut source)
    "cutoff",  #341 (line in Coconut source)
    "partialIterT",  #342 (line in Coconut source)
    "intersperseT",  #343 (line in Coconut source)
    "intercalateT",  #344 (line in Coconut source)
    "runFree",  #345 (line in Coconut source)
    "free",  #346 (line in Coconut source)
    "retract",  #347 (line in Coconut source)
    "iter",  #348 (line in Coconut source)
    "iterM"]  #349 (line in Coconut source)
