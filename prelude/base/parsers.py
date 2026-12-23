#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d81e8b0

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/base/parsers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What lets parsers be used in a monad transformer over them, as MonadParsec's
instances for StateT, ReaderT, and the like do in Haskell. (Only
Text.Megaparsec's parsers work this way: as in Haskell, Text.Parsec's have to
be lifted.)

In a transformer's do block, a parser lifts itself, and a combinator such as
try_ or many takes the transformer's actions too:

    @do
    async def item() -> StateT[int, Parsec, int]:
        n = await decimal
        await modify((.+n))
        return pure(n)

    runStateT(sepBy(item(), char(",")), 0)

A parser that starts such a block is only a parser until its continuation
returns an action like modify's. Such an open parser (is_open) is rebuilt in
the transformer, while any other is lifted as it is, which is much faster.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #23 (line in Coconut source)

from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import asTypeOf  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.classes import ByType  #25 (line in Coconut source)
from prelude.base.classes import Deferred  #25 (line in Coconut source)
from prelude.base.classes import DeferredBind  #25 (line in Coconut source)
from prelude.base.classes import Empty  #25 (line in Coconut source)
from prelude.base.classes import Fail  #25 (line in Coconut source)
from prelude.base.classes import Generalizable  #25 (line in Coconut source)
from prelude.base.classes import Mempty  #25 (line in Coconut source)
from prelude.base.classes import Polymorphic  #25 (line in Coconut source)
from prelude.base.classes import Pure  #25 (line in Coconut source)
from prelude.base.instances import defines  #40 (line in Coconut source)
from prelude.base.instances import method  #40 (line in Coconut source)
from prelude.base.types import Left  #41 (line in Coconut source)
from prelude.base.types import Right  #41 (line in Coconut source)
from prelude.base.types import either  #41 (line in Coconut source)
from prelude.base.types import maybe  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import control  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import liftBaseWith  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _layer  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _restored  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _result  #42 (line in Coconut source)


class Liftable(Generalizable):  #45 (line in Coconut source)
    """
    Base class of parsers, which define __within__(example): the same parser as
    an action of the transformer that example is an action of.
    """  #49 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)

    def generalize(self) -> T.Any:  #52 (line in Coconut source)
        return AnyParser(self)  #52 (line in Coconut source)


    def __within__(self, example: T.Any) -> T.Any:  #54 (line in Coconut source)
        raise NotImplementedError  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)

class AnyParser(_coconut.collections.namedtuple("AnyParser", ('parser',)), Polymorphic):  #58 (line in Coconut source)
    """A parser that might be used in a transformer over it."""  #59 (line in Coconut source)

    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('parser',)  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parser,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #61 (line in Coconut source)
        if (defines)(example, "__lift__"):  #62 (line in Coconut source)
            return _coconut_tail_call_of(self.parser.__within__)(example)  #62 (line in Coconut source)
        return self.parser  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #64 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #66 (line in Coconut source)
        return _coconut_tail_call_of(DeferredBind)(self, func)  #66 (line in Coconut source)


    def __repr__(self) -> str:  #68 (line in Coconut source)
        return repr(self.parser)  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parser',))  #68 (line in Coconut source)

def is_simple(p: T.Any) -> bool:  #71 (line in Coconut source)
    """Whether p is a placeholder that can't have a transformer's actions in it."""  #72 (line in Coconut source)
    return (isinstance)(p, (Pure, Fail, Empty, Mempty))  #73 (line in Coconut source)


# Each of these applies a combinator (func, from a parser to a parser) to an
#  action of a transformer over one, or to a placeholder for one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_simple)  #71 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _over(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], in_transformer: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #80 (line in Coconut source)
        """func(p) for a parser p, and in_transformer(p) for an action of a transformer."""  #80 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('0 name, func, in_transformer, p', {"name": 'str', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "in_transformer": '_coconut.typing.Callable[[T.Any], T.Any]', "p": 'T.Any', "return": 'T.Any'})  #81 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """func(p) for a parser p, and in_transformer(p) for an action of a transformer."""  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #80 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #83 (line in Coconut source)
                func = _coconut_sentinel  #83 (line in Coconut source)
                p = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #83 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Liftable):  #83 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                func = _coconut_match_set_name_func  #83 (line in Coconut source)
                p = _coconut_match_set_name_p  #83 (line in Coconut source)

                return _coconut_tail_call_of(func)(p)  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #84 (line in Coconut source)
                name = _coconut_sentinel  #84 (line in Coconut source)
                func = _coconut_sentinel  #84 (line in Coconut source)
                in_transformer = _coconut_sentinel  #84 (line in Coconut source)
                p = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("in_transformer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("in_transformer")  #84 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #84 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #84 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #84 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_match_temp_3  #84 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, Polymorphic):  #84 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_4  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                name = _coconut_match_set_name_name  #84 (line in Coconut source)
                func = _coconut_match_set_name_func  #84 (line in Coconut source)
                in_transformer = _coconut_match_set_name_in_transformer  #84 (line in Coconut source)
                p = _coconut_match_set_name_p  #84 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(name, lambda example: _over(name, func, in_transformer, (asTypeOf)(p, example)))  #85 (line in Coconut source)
# (a State action at the start of a block, for example)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #87 (line in Coconut source)
                name = _coconut_sentinel  #87 (line in Coconut source)
                func = _coconut_sentinel  #87 (line in Coconut source)
                in_transformer = _coconut_sentinel  #87 (line in Coconut source)
                p = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("in_transformer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("in_transformer")  #87 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #87 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_5  #87 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #87 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_match_temp_7  #87 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Generalizable):  #87 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_8  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                name = _coconut_match_set_name_name  #87 (line in Coconut source)
                func = _coconut_match_set_name_func  #87 (line in Coconut source)
                in_transformer = _coconut_match_set_name_in_transformer  #87 (line in Coconut source)
                p = _coconut_match_set_name_p  #87 (line in Coconut source)

                return _coconut_tail_call_of(_over)(name, func, in_transformer, p.generalize())  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #88 (line in Coconut source)
                in_transformer = _coconut_sentinel  #88 (line in Coconut source)
                p = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("in_transformer" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("in_transformer")  #88 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #88 (line in Coconut source)
                _coconut_match_set_name_in_transformer = _coconut_match_temp_9  #88 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_10  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                in_transformer = _coconut_match_set_name_in_transformer  #88 (line in Coconut source)
                p = _coconut_match_set_name_p  #88 (line in Coconut source)
                if (defines)(p, "__controlT__"):  #88 (line in Coconut source)

                    return _coconut_tail_call_of(in_transformer)(p)  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #89 (line in Coconut source)
                name = _coconut_sentinel  #89 (line in Coconut source)
                p = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("p" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("p")  #89 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                name = _coconut_match_set_name_name  #89 (line in Coconut source)
                p = _coconut_match_set_name_p  #89 (line in Coconut source)

                raise TypeError(f"{name}: expected a parser, but got {p!r}")  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def over_stack(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #93 (line in Coconut source)
    """For a combinator that gives p's own result, such as try_."""  #94 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: (asTypeOf)(control(lambda run: func(run(q))), q), p)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_stack)  #93 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def over_recovery(name: str, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], handler: T.Any, p: T.Any) -> T.Any:  #98 (line in Coconut source)
    """For withRecovery: func(handler, p)."""  #99 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, _coconut_partial(func, handler), lambda q: (asTypeOf)(control(lambda run: func(_coconut_base_compose(handler, (run, 0, False)), run(q))), q), p)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_recovery)  #98 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def over_discarding(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #103 (line in Coconut source)
    """For a combinator that forgets what p did, such as notFollowedBy."""  #104 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: (asTypeOf)(liftBaseWith(lambda run: func(run(q))), q), p)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_discarding)  #103 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def over_looking(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #108 (line in Coconut source)
    """For lookAhead, which keeps p's result, but not its effects."""  #109 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: _layer(q, lambda run: (bind)(over_looking(name, func, run(q)),  #110 (line in Coconut source)
        (lambda state: maybe(pure(state), _coconut_base_compose(pure, (run, 0, False)), _result(q, state)))))  #111 (line in Coconut source)
        , p)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_looking)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def over_observing(name: str, func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #115 (line in Coconut source)
    """For observing, which keeps p's effects only if it succeeds."""  #116 (line in Coconut source)
    return _coconut_tail_call_of(_over)(name, func, lambda q: _layer(q, lambda run: (bind)(over_observing(name, func, run(q)), _coconut_lambda_partial(either,  #117 (line in Coconut source)
        lambda err: run(pure(Left(err))), lambda state: run(fmap(Right, _restored(q, state))))))  #118 (line in Coconut source)
        , p)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_observing)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def lift_whole(parser: T.Any, example: T.Any) -> T.Any:  #122 (line in Coconut source)
    return _coconut_tail_call_of(method(example, "__lift__"))(parser)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift_whole)  #122 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "Liftable",  #126 (line in Coconut source)
    "AnyParser",  #127 (line in Coconut source)
    "is_simple",  #128 (line in Coconut source)
    "over_stack",  #129 (line in Coconut source)
    "over_recovery",  #130 (line in Coconut source)
    "over_discarding",  #131 (line in Coconut source)
    "over_looking",  #132 (line in Coconut source)
    "over_observing",  #133 (line in Coconut source)
    "lift_whole"]  #134 (line in Coconut source)
