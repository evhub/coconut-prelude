#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7e5db47f

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/base/do_notation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's do notation, using Python coroutines (or generators).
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import builtins as _builtins  #6 (line in Coconut source)
import functools as _functools  #7 (line in Coconut source)
import inspect as _inspect  #8 (line in Coconut source)
import re as _re  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import Polymorphic  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import fail  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)


def _advance(gen: T.Any, value: T.Any) -> (_coconut.typing.Tuple[bool, T.Any]):  #16 (line in Coconut source)
    """Send value into gen, returning (True, awaited or yielded) or (False, returned)."""  #17 (line in Coconut source)
    try:  #18 (line in Coconut source)
        return (True, gen.send(value))  #19 (line in Coconut source)
    except StopIteration as err:  #20 (line in Coconut source)
        return (False, err.value)  #21 (line in Coconut source)
    except MatchError as err:  #22 (line in Coconut source)
# (the pattern of an await in the block itself, and not one in what it calls)
        if not _binding.search(err.pattern or "") or (None if (__coconut_none_coalesce_0__ := err.__traceback__) is None else (None if (__coconut_none_coalesce_1__ := __coconut_none_coalesce_0__.tb_next) is None else __coconut_none_coalesce_1__.tb_next)) is not None:  #24 (line in Coconut source)
            raise  #25 (line in Coconut source)
        return (True, err)  #26 (line in Coconut source)
    except TypeError as err:  #27 (line in Coconut source)
        found = _bad_await.fullmatch(str(err))  #28 (line in Coconut source)
        if found is None:  #29 (line in Coconut source)
            raise  #30 (line in Coconut source)
        raise TypeError(f"{err} in a do block{_await_hint(found[1] or found[2])}") from err  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #16 (line in Coconut source)


_binding = _re.compile(r"=\s*\(*(await|yield)\b")  #34 (line in Coconut source)

# (3.14 changed the message)
_bad_await = _re.compile(r"object (\S+) can't be used in 'await' expression|'(\S+)' object can't be awaited")  #37 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    def _await_hint(name: str) -> str:  #40 (line in Coconut source)
        """What to await instead of a value of the type with this name."""  #40 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'str'})  #40 (line in Coconut source)
    def _await_hint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """What to await instead of a value of the type with this name."""  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #40 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                if _coconut_match_args[0] == "lift":  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)

                return ": this is Coconut's own lift, and Haskell's is in prelude.Control.Monad.Trans.Class (from ... import \\lift)"  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_check_0 = False  #45 (line in Coconut source)
                if not _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut_match_temp_0 == "function":  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)

                if not _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut_match_temp_0 == "method":  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)

                if not _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut_match_temp_0 == "partial":  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)

                if not _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut_match_temp_0 == "builtin_function_or_method":  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)

                if not _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut_match_temp_0 == "type":  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)


            if _coconut_match_check_0:  #45 (line in Coconut source)

                return "; is it missing its arguments? (To await a function, for the reader monad, use await among(f).)"  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #47 (line in Coconut source)
                name = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #47 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #47 (line in Coconut source)
                if not _coconut_match_kwargs:  #47 (line in Coconut source)
                    _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                name = _coconut_match_set_name_name  #47 (line in Coconut source)
                if (hasattr)(getattr(_builtins, name, None), "__iter__"):  #48 (line in Coconut source)

                    return f"; use await among(xs), if this is the {name} monad"  #49 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut_match_check_0 = False  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)

                return ", which only actions can be used in"  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _await_hint:', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




class _Block(_coconut.typing.NamedTuple("_Block", [("start", '_coconut.typing.Callable[[], T.Any]'), ("finish", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #53 (line in Coconut source)
    """
    A do block: start() begins it afresh, as a coroutine or a generator, and
    finish turns what it returns into an action.
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('start', 'finish')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        start: _coconut.typing.Callable[[], T.Any]  #53 (line in Coconut source)
        finish: _coconut.typing.Callable[[T.Any], T.Any]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, finish,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    def replay(self, history: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[bool, T.Any])]):  #59 (line in Coconut source)
        """
        Start the block afresh and send it the results in history, which is
        a linked list, (last, (the one before, ...)), so that a long block
        doesn't copy it for every await.
        """  #64 (line in Coconut source)
        gen = self.start()  #65 (line in Coconut source)
        results = [*unfold(lambda rest: rest or None, history),]  #66 (line in Coconut source)
        return (gen, reduce(lambda _, x: _advance(gen, x), reversed(results), _advance(gen, None)))  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def run(self) -> T.Any:  #69 (line in Coconut source)
        """The block as a single action."""  #70 (line in Coconut source)
        gen, step = self.replay(())  #71 (line in Coconut source)
        return _coconut_tail_call_of(_continue)(self, (), gen, step)  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'finish'))  #72 (line in Coconut source)

def _check_ending(last: T.Any, val: T.Any) -> None:  #75 (line in Coconut source)
    """Explain the mistake of ending a block with a plain value (which can't be recognized in every monad)."""  #76 (line in Coconut source)
    if (isinstance)(last, Monadic) and not (  #77 (line in Coconut source)
        (isinstance)(last, Polymorphic) or (isinstance)(val, Monadic) or (defines)(val, "__bind__")):  #78 (line in Coconut source)
        raise TypeError(  #80 (line in Coconut source)
            f"a do block has to end in an action, like the {type(last).__name__} before it, but this one returned "  #81 (line in Coconut source)
            + f"{val!r}; to give back a plain value, return pure(value)")  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_ending)  #75 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _unmatched(err: MatchError, last: T.Any) -> T.Any:  #86 (line in Coconut source)
        """What a block does if the result of the action last doesn't match its pattern, which is to fail."""  #86 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 err, last', {"err": 'MatchError', "last": 'T.Any', "return": 'T.Any'})  #87 (line in Coconut source)
    def _unmatched(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """What a block does if the result of the action last doesn't match its pattern, which is to fail."""  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #86 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_sentinel  #89 (line in Coconut source)
                err = _coconut_sentinel  #89 (line in Coconut source)
                last = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("last" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("last")  #89 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #89 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_temp_3  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                err = _coconut_match_set_name_err  #89 (line in Coconut source)
                last = _coconut_match_set_name_last  #89 (line in Coconut source)
                if (isinstance)(last, Polymorphic) or type(last) in (list, tuple) or (defines)(last, "__fail__"):  #89 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(fail(f"Pattern match failure in a do block: {err}"), last)  #90 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_check_1 = False  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #91 (line in Coconut source)
                err = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_args[0]  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                err = _coconut_match_set_name_err  #91 (line in Coconut source)

                raise err  #92 (line in Coconut source)


# the actions whose result is already there:

        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unmatched:', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




_HOLDING = (Just, Right)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _continue(block: _Block, history: T.Tuple[T.Any, ...], gen: T.Any, step: (_coconut.typing.Tuple[bool, T.Any]), last: T.Any=None) -> T.Any:  #99 (line in Coconut source)
    while True:  #99 (line in Coconut source)
        running, found = step  #100 (line in Coconut source)
        if not running:  #101 (line in Coconut source)
            result = block.finish(found)  #102 (line in Coconut source)
            _check_ending(last, result)  #103 (line in Coconut source)
            if (isinstance)(last, _HOLDING):  #104 (line in Coconut source)
                return _coconut_tail_call_of((asTypeOf))(result, last)  #104 (line in Coconut source)
            return result  #104 (line in Coconut source)
        if (isinstance)(found, MatchError):  #105 (line in Coconut source)
            return _coconut_tail_call_of(_unmatched)(found, last)  #106 (line in Coconut source)
        val = (asTypeOf)(found, last) if (isinstance)(last, _HOLDING) else found  #107 (line in Coconut source)
        if (isinstance)(val, _HOLDING):  #108 (line in Coconut source)
# binding these is only passing on what's inside, which a loop (this
#  is a tail call) does in less time than bind, and without its stack
            try:  #111 (line in Coconut source)
                _coconut_tre_check_0 = _continue is _coconut_recursive_func_0  #111 (line in Coconut source)
            except _coconut.NameError:  #111 (line in Coconut source)
                _coconut_tre_check_0 = False  #111 (line in Coconut source)
            if _coconut_tre_check_0:  #111 (line in Coconut source)
                (block, history, gen, step, last,) = (block, (val[0], history), gen, _advance(gen, val[0]), val,)  #111 (line in Coconut source)
                continue  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                return _coconut_tail_call_of(_continue)(block, (val[0], history), gen, _advance(gen, val[0]), val)  #111 (line in Coconut source)

        resumed = [False,]  #112 (line in Coconut source)
# (a lambda, since making a function with annotations for every await would be slow)
        return _coconut_tail_call_of((bind))(val, (lambda x: _resume(block, (x, history), gen, resumed, val)))  #114 (line in Coconut source)
        return None  #99 (line in Coconut source)


_coconut_recursive_func_0 = _continue  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #99 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _resume(block: _Block, history: T.Tuple[T.Any, ...], gen: T.Any, resumed: T.List[bool], last: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    What a block does after the action last, with its result at the front of
    history. The first time, gen can just go on; if a monad uses its
    continuation again (as the list monad does), a fresh copy is replayed.
    """  #122 (line in Coconut source)
    if not resumed[0]:  #123 (line in Coconut source)
        resumed[0] = True  # NOQA (tracking whether gen has been resumed yet)  #124 (line in Coconut source)
        return _coconut_tail_call_of(_continue)(block, history, gen, _advance(gen, history[0]), last)  #125 (line in Coconut source)
    fresh_gen, fresh_step = block.replay(history)  #126 (line in Coconut source)
    return _coconut_tail_call_of(_continue)(block, history, fresh_gen, fresh_step, last)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #117 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _do_binds(monads: T.List[T.Any], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('1 monads, func', {"monads": 'T.List[T.Any]', "func": '_coconut.typing.Callable[..., T.Any]', "return": 'T.Any'})  #131 (line in Coconut source)
    def _do_binds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #130 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_2:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #132 (line in Coconut source)
                func = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #132 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 0):  #132 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_5  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                func = _coconut_match_set_name_func  #132 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #132 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _do_binds:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)

                return _coconut_tail_call_of(func)()  #132 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #133 (line in Coconut source)
                m = _coconut_sentinel  #133 (line in Coconut source)
                ms = _coconut_sentinel  #133 (line in Coconut source)
                func = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #133 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) >= 1):  #133 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_6[0]  #133 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_7  #133 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_6)[1:]  #133 (line in Coconut source)
                    _coconut_match_set_name_ms = _coconut_match_temp_8  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_2 = True  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                m = _coconut_match_set_name_m  #133 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #133 (line in Coconut source)
                func = _coconut_match_set_name_func  #133 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #133 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _do_binds:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, (lambda x: _do_binds(ms, _coconut_partial(func, x))))  #133 (line in Coconut source)



        if _coconut_match_check_2 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _do_binds:', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




if TYPE_CHECKING:  #136 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #136 (line in Coconut source)
    _coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #136 (line in Coconut source)
    @_coconut.typing.overload  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def do(block: _coconut.typing.Callable[_coconut_typevar_P_0, T.Coroutine[T.Any, T.Any, _coconut_typevar_M_0]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, _coconut_typevar_M_0]:  #136 (line in Coconut source)
        """
    do turns an async function into a Haskell-style do block, where
    x = await m binds the result of the action m to x, such that
        @do
        async def result(x: int) -> Maybe[int]:
            a = await m1(x)
            b = await m2(a)
            return Just(a + b)
    is equivalent to the Haskell
        result :: Int -> Maybe Int
        result x = do
            a <- m1 x
            b <- m2 a
            return (a + b)
    As in Haskell, a block ends in an action, so to give back a plain value,
    return it in the monad (return pure(a + b), or Just(a + b) here). A
    type checker knows the type of each awaited result and checks the block
    against its return type.

    A pattern on the left, as in Just(x) = await m, makes the block fail (as
    fail does in its monad) if the result doesn't match it. In a monad that
    can't fail, like State, that's a MatchError.

    Any type with Monadic as a base class can be awaited; for a list (or
    any of Python's own types), use await among(xs).
    A monad that uses its continuation more than once, like the list monad,
    runs the rest of the block again for each result, by replaying it from
    the start, so blocks shouldn't have side effects outside their actions.

    do also accepts a generator function, where each yield binds the result
    of an action (of any monad, lists included) and the returned value is
    wrapped in pure. A type checker can't see through a generator block.

    Lastly, do([m1, m2, ...], func) is equivalent to the sequence of binds
        m1 `bind` (x1 => m2 `bind` (x2 => ... func(x1, x2, ...)))
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
    @_coconut.typing.overload  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def do(block: _coconut.typing.Callable[_coconut_typevar_P_0, T.Generator[T.Any, T.Any, T.Any]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, T.Any]:  #136 (line in Coconut source)
        """
    do turns an async function into a Haskell-style do block, where
    x = await m binds the result of the action m to x, such that
        @do
        async def result(x: int) -> Maybe[int]:
            a = await m1(x)
            b = await m2(a)
            return Just(a + b)
    is equivalent to the Haskell
        result :: Int -> Maybe Int
        result x = do
            a <- m1 x
            b <- m2 a
            return (a + b)
    As in Haskell, a block ends in an action, so to give back a plain value,
    return it in the monad (return pure(a + b), or Just(a + b) here). A
    type checker knows the type of each awaited result and checks the block
    against its return type.

    A pattern on the left, as in Just(x) = await m, makes the block fail (as
    fail does in its monad) if the result doesn't match it. In a monad that
    can't fail, like State, that's a MatchError.

    Any type with Monadic as a base class can be awaited; for a list (or
    any of Python's own types), use await among(xs).
    A monad that uses its continuation more than once, like the list monad,
    runs the rest of the block again for each result, by replaying it from
    the start, so blocks shouldn't have side effects outside their actions.

    do also accepts a generator function, where each yield binds the result
    of an action (of any monad, lists included) and the returned value is
    wrapped in pure. A type checker can't see through a generator block.

    Lastly, do([m1, m2, ...], func) is equivalent to the sequence of binds
        m1 `bind` (x1 => m2 `bind` (x2 => ... func(x1, x2, ...)))
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
    @_coconut.typing.overload  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def do(block: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #136 (line in Coconut source)
        """
    do turns an async function into a Haskell-style do block, where
    x = await m binds the result of the action m to x, such that
        @do
        async def result(x: int) -> Maybe[int]:
            a = await m1(x)
            b = await m2(a)
            return Just(a + b)
    is equivalent to the Haskell
        result :: Int -> Maybe Int
        result x = do
            a <- m1 x
            b <- m2 a
            return (a + b)
    As in Haskell, a block ends in an action, so to give back a plain value,
    return it in the monad (return pure(a + b), or Just(a + b) here). A
    type checker knows the type of each awaited result and checks the block
    against its return type.

    A pattern on the left, as in Just(x) = await m, makes the block fail (as
    fail does in its monad) if the result doesn't match it. In a monad that
    can't fail, like State, that's a MatchError.

    Any type with Monadic as a base class can be awaited; for a list (or
    any of Python's own types), use await among(xs).
    A monad that uses its continuation more than once, like the list monad,
    runs the rest of the block again for each result, by replaying it from
    the start, so blocks shouldn't have side effects outside their actions.

    do also accepts a generator function, where each yield binds the result
    of an action (of any monad, lists included) and the returned value is
    wrapped in pure. A type checker can't see through a generator block.

    Lastly, do([m1, m2, ...], func) is equivalent to the sequence of binds
        m1 `bind` (x1 => m2 `bind` (x2 => ... func(x1, x2, ...)))
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def do(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    do turns an async function into a Haskell-style do block, where
    x = await m binds the result of the action m to x, such that
        @do
        async def result(x: int) -> Maybe[int]:
            a = await m1(x)
            b = await m2(a)
            return Just(a + b)
    is equivalent to the Haskell
        result :: Int -> Maybe Int
        result x = do
            a <- m1 x
            b <- m2 a
            return (a + b)
    As in Haskell, a block ends in an action, so to give back a plain value,
    return it in the monad (return pure(a + b), or Just(a + b) here). A
    type checker knows the type of each awaited result and checks the block
    against its return type.

    A pattern on the left, as in Just(x) = await m, makes the block fail (as
    fail does in its monad) if the result doesn't match it. In a monad that
    can't fail, like State, that's a MatchError.

    Any type with Monadic as a base class can be awaited; for a list (or
    any of Python's own types), use await among(xs).
    A monad that uses its continuation more than once, like the list monad,
    runs the rest of the block again for each result, by replaying it from
    the start, so blocks shouldn't have side effects outside their actions.

    do also accepts a generator function, where each yield binds the result
    of an action (of any monad, lists included) and the returned value is
    wrapped in pure. A type checker can't see through a generator block.

    Lastly, do([m1, m2, ...], func) is equivalent to the sequence of binds
        m1 `bind` (x1 => m2 `bind` (x2 => ... func(x1, x2, ...)))
    """  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params(('0 block', '0 monads, func', '0 *_coconut_match_args'))  #172 (line in Coconut source)
    def do(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    do turns an async function into a Haskell-style do block, where
    x = await m binds the result of the action m to x, such that
        @do
        async def result(x: int) -> Maybe[int]:
            a = await m1(x)
            b = await m2(a)
            return Just(a + b)
    is equivalent to the Haskell
        result :: Int -> Maybe Int
        result x = do
            a <- m1 x
            b <- m2 a
            return (a + b)
    As in Haskell, a block ends in an action, so to give back a plain value,
    return it in the monad (return pure(a + b), or Just(a + b) here). A
    type checker knows the type of each awaited result and checks the block
    against its return type.

    A pattern on the left, as in Just(x) = await m, makes the block fail (as
    fail does in its monad) if the result doesn't match it. In a monad that
    can't fail, like State, that's a MatchError.

    Any type with Monadic as a base class can be awaited; for a list (or
    any of Python's own types), use await among(xs).
    A monad that uses its continuation more than once, like the list monad,
    runs the rest of the block again for each result, by replaying it from
    the start, so blocks shouldn't have side effects outside their actions.

    do also accepts a generator function, where each yield binds the result
    of an action (of any monad, lists included) and the returned value is
    wrapped in pure. A type checker can't see through a generator block.

    Lastly, do([m1, m2, ...], func) is equivalent to the sequence of binds
        m1 `bind` (x1 => m2 `bind` (x2 => ... func(x1, x2, ...)))
    """  #136 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_3:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_sentinel  #176 (line in Coconut source)
                block = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #176 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_9  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_3 = True  #176 (line in Coconut source)
            if _coconut_match_check_3:  #176 (line in Coconut source)
                block = _coconut_match_set_name_block  #176 (line in Coconut source)
                if _inspect.iscoroutinefunction(block):  #176 (line in Coconut source)

                    return _coconut_tail_call_of(_functools.wraps(block))(lambda *args, **kwargs: _Block(_coconut_partial(block, *args, **kwargs), ident).run())  #177 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_3 = False  #176 (line in Coconut source)

        if not _coconut_match_check_3:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_sentinel  #178 (line in Coconut source)
                block = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #178 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_10  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_3 = True  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)
                block = _coconut_match_set_name_block  #178 (line in Coconut source)
                if _inspect.isgeneratorfunction(block):  #178 (line in Coconut source)

                    return _coconut_tail_call_of(_functools.wraps(block))(lambda *args, **kwargs: _Block(_coconut_partial(block, *args, **kwargs), pure).run())  #179 (line in Coconut source)
                else:  #178 (line in Coconut source)
                    _coconut_match_check_3 = False  #178 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                _coconut_match_set_name_monads = _coconut_sentinel  #180 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #180 (line in Coconut source)
                monads = _coconut_sentinel  #180 (line in Coconut source)
                func = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("monads" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("monads")  #180 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #180 (line in Coconut source)
                _coconut_match_set_name_monads = _coconut_match_temp_11  #180 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_3 = True  #180 (line in Coconut source)
            if _coconut_match_check_3:  #180 (line in Coconut source)
                monads = _coconut_match_set_name_monads  #180 (line in Coconut source)
                func = _coconut_match_set_name_func  #180 (line in Coconut source)

                return _coconut_tail_call_of(_do_binds)(list(monads), func)  #180 (line in Coconut source)

        if not _coconut_match_check_3:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #181 (line in Coconut source)
            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                _coconut_match_check_3 = True  #181 (line in Coconut source)
            if _coconut_match_check_3:  #181 (line in Coconut source)

                raise TypeError("do takes an async function, a generator function, or a list of monads and a function")  #182 (line in Coconut source)



        if _coconut_match_check_3 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def do[M, **P]:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




class _Among(_coconut.typing.NamedTuple("_Among", [("monad", 'T.Any')])):  #185 (line in Coconut source)
    """What among returns: something to await that isn't Monadic itself."""  #186 (line in Coconut source)

    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('monad',)  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        monad: T.Any  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (monad,) = _coconut.data_field_getters(1)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, T.Any]:  #188 (line in Coconut source)
        return (yield self.monad)  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('monad',))  #189 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #192 (line in Coconut source)

def among(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.Awaitable[_coconut_typevar_A_0]:  #192 (line in Coconut source)
    """
    among lets a list (or any other iterable, or a function, for the reader
    monad) be awaited in an @do async def block (see do), since Python's own
    types can't be awaited themselves:
        @do
        async def pythagorean(n: int) -> T.List[(int; int; int)]:
            a = await among([*range(1, n)])
            b = await among([*range(a, n)])
            c = await among([*range(b, n)])
            await guard(a**2 + b**2 == c**2)
            return [(a, b, c)]
    """  #204 (line in Coconut source)
    return _Among(xs)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(among)  #192 (line in Coconut source)


__all__ = ["do", "among"]  #208 (line in Coconut source)
