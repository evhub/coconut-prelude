#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3f3e415

# Compiled with Coconut version 3.4.0-post_dev24
# This file was compiled from ../../prelude-source/base/do_notation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's do notation, using Python coroutines (or generators).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev24', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
    except TypeError as err:  #22 (line in Coconut source)
        found = _bad_await.fullmatch(str(err))  #23 (line in Coconut source)
        if found is None:  #24 (line in Coconut source)
            raise  #25 (line in Coconut source)
        raise TypeError(f"{err} in a do block{_await_hint(found[1] or found[2])}") from err  #26 (line in Coconut source)


# (3.14 changed the message)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #16 (line in Coconut source)


_bad_await = _re.compile(r"object (\S+) can't be used in 'await' expression|'(\S+)' object can't be awaited")  #30 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    def _await_hint(name: str) -> str:  #33 (line in Coconut source)
        """What to await instead of a value of the type with this name."""  #33 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'str'})  #33 (line in Coconut source)
    def _await_hint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """What to await instead of a value of the type with this name."""  #33 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #33 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                if _coconut_match_args[0] == "lift":  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)

                return ": this is Coconut's own lift, and Haskell's is in prelude.Control.Monad.Trans.Class (from ... import \\lift)"  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_check_0 = False  #38 (line in Coconut source)
                if not _coconut_match_check_0:  #38 (line in Coconut source)
                    if _coconut_match_args[0] == "function":  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)

                if not _coconut_match_check_0:  #38 (line in Coconut source)
                    if _coconut_match_args[0] == "method":  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)

                if not _coconut_match_check_0:  #38 (line in Coconut source)
                    if _coconut_match_args[0] == "partial":  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)

                if not _coconut_match_check_0:  #38 (line in Coconut source)
                    if _coconut_match_args[0] == "builtin_function_or_method":  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)

                if not _coconut_match_check_0:  #38 (line in Coconut source)
                    if _coconut_match_args[0] == "type":  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)


            if _coconut_match_check_0:  #38 (line in Coconut source)

                return "; is it missing its arguments? (To await a function, for the reader monad, use await among(f).)"  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #40 (line in Coconut source)
                name = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #40 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_0  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                name = _coconut_match_set_name_name  #40 (line in Coconut source)
                if (hasattr)(getattr(_builtins, name, None), "__iter__"):  #41 (line in Coconut source)

                    return f"; use await among(xs), if this is the {name} monad"  #42 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)

                return ", which only actions can be used in"  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _await_hint:', _coconut_match_args)  #33 (line in Coconut source)




class _Block(_coconut.typing.NamedTuple("_Block", [("start", '_coconut.typing.Callable[[], T.Any]'), ("finish", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #46 (line in Coconut source)
    """
    A do block: start() begins it afresh, as a coroutine or a generator, and
    finish turns what it returns into an action.
    """  #50 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('start', 'finish')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        start: _coconut.typing.Callable[[], T.Any]  #46 (line in Coconut source)
        finish: _coconut.typing.Callable[[T.Any], T.Any]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, finish,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    def replay(self, history: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[bool, T.Any])]):  #52 (line in Coconut source)
        """
        Start the block afresh and send it the results in history, which is
        a linked list, (last, (the one before, ...)), so that a long block
        doesn't copy it for every await.
        """  #57 (line in Coconut source)
        gen = self.start()  #58 (line in Coconut source)
        results = [*unfold(lambda rest: rest or None, history),]  #59 (line in Coconut source)
        return (gen, reduce(lambda _, x: _advance(gen, x), reversed(results), _advance(gen, None)))  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def run(self) -> T.Any:  #62 (line in Coconut source)
        """The block as a single action."""  #63 (line in Coconut source)
        gen, step = self.replay(())  #64 (line in Coconut source)
        return _coconut_tail_call_of(_continue)(self, (), gen, step)  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'finish'))  #65 (line in Coconut source)

def _check_ending(last: T.Any, val: T.Any) -> None:  #68 (line in Coconut source)
    """Explain the mistake of ending a block with a plain value (which can't be recognized in every monad)."""  #69 (line in Coconut source)
    if (isinstance)(last, Monadic) and not (  #70 (line in Coconut source)
        (isinstance)(last, Polymorphic) or (isinstance)(val, Monadic) or (defines)(val, "__bind__")):  #71 (line in Coconut source)
        raise TypeError(  #73 (line in Coconut source)
            f"a do block has to end in an action, like the {type(last).__name__} before it, but this one returned "  #74 (line in Coconut source)
            + f"{val!r}; to give back a plain value, return pure(value)")  #75 (line in Coconut source)


# the actions whose result is already there:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_ending)  #68 (line in Coconut source)


_HOLDING = (Just, Right)  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _continue(block: _Block, history: T.Tuple[T.Any, ...], gen: T.Any, step: (_coconut.typing.Tuple[bool, T.Any]), last: T.Any=None) -> T.Any:  #83 (line in Coconut source)
    while True:  #83 (line in Coconut source)
        running, found = step  #84 (line in Coconut source)
        if not running:  #85 (line in Coconut source)
            result = block.finish(found)  #86 (line in Coconut source)
            _check_ending(last, result)  #87 (line in Coconut source)
            if (isinstance)(last, _HOLDING):  #88 (line in Coconut source)
                return _coconut_tail_call_of((asTypeOf))(result, last)  #88 (line in Coconut source)
            return result  #88 (line in Coconut source)
        val = (asTypeOf)(found, last) if (isinstance)(last, _HOLDING) else found  #89 (line in Coconut source)
        if (isinstance)(val, _HOLDING):  #90 (line in Coconut source)
# binding these is only passing on what's inside, which a loop (this
#  is a tail call) does in less time than bind, and without its stack
            try:  #93 (line in Coconut source)
                _coconut_tre_check_0 = _continue is _coconut_recursive_func_0  #93 (line in Coconut source)
            except _coconut.NameError:  #93 (line in Coconut source)
                _coconut_tre_check_0 = False  #93 (line in Coconut source)
            if _coconut_tre_check_0:  #93 (line in Coconut source)
                (block, history, gen, step, last,) = (block, (val[0], history), gen, _advance(gen, val[0]), val,)  #93 (line in Coconut source)
                continue  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                return _coconut_tail_call_of(_continue)(block, (val[0], history), gen, _advance(gen, val[0]), val)  #93 (line in Coconut source)

        resumed = [False,]  #94 (line in Coconut source)
# (a lambda, since making a function with annotations for every await would be slow)
        return _coconut_tail_call_of((bind))(val, (lambda x: _resume(block, (x, history), gen, resumed, val)))  #96 (line in Coconut source)
        return None  #83 (line in Coconut source)


_coconut_recursive_func_0 = _continue  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #83 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _resume(block: _Block, history: T.Tuple[T.Any, ...], gen: T.Any, resumed: T.List[bool], last: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    What a block does after the action last, with its result at the front of
    history. The first time, gen can just go on; if a monad uses its
    continuation again (as the list monad does), a fresh copy is replayed.
    """  #104 (line in Coconut source)
    if not resumed[0]:  #105 (line in Coconut source)
        resumed[0] = True  # NOQA (tracking whether gen has been resumed yet)  #106 (line in Coconut source)
        return _coconut_tail_call_of(_continue)(block, history, gen, _advance(gen, history[0]), last)  #107 (line in Coconut source)
    fresh_gen, fresh_step = block.replay(history)  #108 (line in Coconut source)
    return _coconut_tail_call_of(_continue)(block, history, fresh_gen, fresh_step, last)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #99 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _do_binds(monads: T.List[T.Any], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #112 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('1 monads, func', {"monads": 'T.List[T.Any]', "func": '_coconut.typing.Callable[..., T.Any]', "return": 'T.Any'})  #113 (line in Coconut source)
    def _do_binds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #112 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #114 (line in Coconut source)
                func = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #114 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #114 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                func = _coconut_match_set_name_func  #114 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #114 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _do_binds:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                return _coconut_tail_call_of(func)()  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #115 (line in Coconut source)
                m = _coconut_sentinel  #115 (line in Coconut source)
                ms = _coconut_sentinel  #115 (line in Coconut source)
                func = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #115 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) >= 1):  #115 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_3[0]  #115 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_4  #115 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.list(_coconut_match_temp_3)[1:]  #115 (line in Coconut source)
                    _coconut_match_set_name_ms = _coconut_match_temp_5  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                m = _coconut_match_set_name_m  #115 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #115 (line in Coconut source)
                func = _coconut_match_set_name_func  #115 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #115 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _do_binds:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, (lambda x: _do_binds(ms, _coconut_partial(func, x))))  #115 (line in Coconut source)



        if _coconut_match_check_1 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _do_binds:', _coconut_match_args)  #112 (line in Coconut source)




if TYPE_CHECKING:  #118 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #118 (line in Coconut source)
    _coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #118 (line in Coconut source)
    @_coconut.typing.overload  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def do(block: _coconut.typing.Callable[_coconut_typevar_P_0, T.Coroutine[T.Any, T.Any, _coconut_typevar_M_0]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, _coconut_typevar_M_0]:  #118 (line in Coconut source)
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
    """  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
    @_coconut.typing.overload  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def do(block: _coconut.typing.Callable[_coconut_typevar_P_0, T.Generator[T.Any, T.Any, T.Any]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, T.Any]:  #118 (line in Coconut source)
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
    """  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
    @_coconut.typing.overload  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def do(block: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #118 (line in Coconut source)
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
    """  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def do(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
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
    """  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params(('0 block', '0 monads, func', '0 *_coconut_match_args'))  #150 (line in Coconut source)
    def do(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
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
    """  #118 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #118 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_2:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_sentinel  #154 (line in Coconut source)
                block = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #154 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_6  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                block = _coconut_match_set_name_block  #154 (line in Coconut source)
                if _inspect.iscoroutinefunction(block):  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_functools.wraps(block))(lambda *args, **kwargs: _Block(_coconut_partial(block, *args, **kwargs), ident).run())  #155 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut_match_check_2 = False  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_sentinel  #156 (line in Coconut source)
                block = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #156 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_7  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                block = _coconut_match_set_name_block  #156 (line in Coconut source)
                if _inspect.isgeneratorfunction(block):  #156 (line in Coconut source)

                    return _coconut_tail_call_of(_functools.wraps(block))(lambda *args, **kwargs: _Block(_coconut_partial(block, *args, **kwargs), pure).run())  #157 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_2 = False  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                _coconut_match_set_name_monads = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #158 (line in Coconut source)
                monads = _coconut_sentinel  #158 (line in Coconut source)
                func = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("monads" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("monads")  #158 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #158 (line in Coconut source)
                _coconut_match_set_name_monads = _coconut_match_temp_8  #158 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                monads = _coconut_match_set_name_monads  #158 (line in Coconut source)
                func = _coconut_match_set_name_func  #158 (line in Coconut source)

                return _coconut_tail_call_of(_do_binds)(list(monads), func)  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
            if not _coconut_match_kwargs:  #159 (line in Coconut source)
                _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)

                raise TypeError("do takes an async function, a generator function, or a list of monads and a function")  #160 (line in Coconut source)



        if _coconut_match_check_2 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def do[M, **P]:', _coconut_match_args)  #118 (line in Coconut source)




class _Among(_coconut.typing.NamedTuple("_Among", [("monad", 'T.Any')])):  #163 (line in Coconut source)
    """What among returns: something to await that isn't Monadic itself."""  #164 (line in Coconut source)

    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('monad',)  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        monad: T.Any  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (monad,) = _coconut.data_field_getters(1)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, T.Any]:  #166 (line in Coconut source)
        return (yield self.monad)  #167 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('monad',))  #167 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #170 (line in Coconut source)

def among(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.Awaitable[_coconut_typevar_A_0]:  #170 (line in Coconut source)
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
    """  #182 (line in Coconut source)
    return _Among(xs)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(among)  #170 (line in Coconut source)


__all__ = ["do", "among"]  #186 (line in Coconut source)
