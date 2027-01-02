#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6185ac9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/base/do_notation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's do notation, using Python coroutines (or generators).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import builtins as _builtins  #6 (line in Coconut source)
import functools as _functools  #7 (line in Coconut source)
import inspect as _inspect  #8 (line in Coconut source)
import re as _re  #9 (line in Coconut source)
import sys as _sys  #10 (line in Coconut source)

from prelude.base.classes import Generalizable  #12 (line in Coconut source)
from prelude.base.classes import Monadic  #12 (line in Coconut source)
from prelude.base.classes import Polymorphic  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #12 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import fail  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.masking import _masked  #21 (line in Coconut source)
from prelude.base.instances import defines  #22 (line in Coconut source)
from prelude.base.instances import method  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)


def _advance(gen: T.Any, value: T.Any) -> (_coconut.typing.Tuple[bool, T.Any]):  #26 (line in Coconut source)
    """Send value into gen, returning (True, awaited or yielded) or (False, returned)."""  #27 (line in Coconut source)
    try:  #28 (line in Coconut source)
        return (True, gen.send(value))  #29 (line in Coconut source)
    except StopIteration as err:  #30 (line in Coconut source)
        return (False, err.value)  #31 (line in Coconut source)
    except MatchError as err:  #32 (line in Coconut source)
        # (the pattern of an await in the block itself, and not one in what it calls)
        if (  #34 (line in Coconut source)
            not _binding.search(err.pattern or "")  #35 (line in Coconut source)
            or (None if (__coconut_none_coalesce_0__ := err.__traceback__) is None else (None if (__coconut_none_coalesce_1__ := __coconut_none_coalesce_0__.tb_next) is None else __coconut_none_coalesce_1__.tb_next)) is not None):  #36 (line in Coconut source)
            raise  #38 (line in Coconut source)
        return (True, err)  #39 (line in Coconut source)
    except TypeError as err:  #40 (line in Coconut source)
        found = _bad_await.fullmatch(str(err))  #41 (line in Coconut source)
        if found is None:  #42 (line in Coconut source)
            raise  #43 (line in Coconut source)
        raise TypeError(  #44 (line in Coconut source)
            f"{err} in a do block{_await_hint(found[1] or found[2])}"  #45 (line in Coconut source)
            ) from err  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #26 (line in Coconut source)


_binding = _re.compile(r"=\s*\(*(await|yield)\b")  #49 (line in Coconut source)

# (3.14 changed the message)
_bad_await = _re.compile(  #52 (line in Coconut source)
    r"object (\S+) can't be used in 'await' expression|'(\S+)' object can't be awaited")  #53 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    def _await_hint(name: str) -> str:  #57 (line in Coconut source)
        """What to await instead of a value of the type with this name."""  #57 (line in Coconut source)

        if name == "lift":  #60 (line in Coconut source)
            return ": this is Coconut's own lift, and Haskell's is in prelude.Control.Monad.Trans.Class (from ... import \\lift)"  #61 (line in Coconut source)
        if (name == "function" or name == "method" or name == "partial" or name == "builtin_function_or_method" or name == "type"):  #62 (line in Coconut source)
            return "; is it missing its arguments? (To await a function, for the reader monad, use await among(f).)"  #63 (line in Coconut source)
        if (hasattr)(getattr(_builtins, name, None), "__iter__"):  #66 (line in Coconut source)
            return f"; use await among(xs), if this is the {name} monad"  #67 (line in Coconut source)
        return ", which only actions can be used in"  #68 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'str'})  #57 (line in Coconut source)
    def _await_hint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """What to await instead of a value of the type with this name."""  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                if _coconut_match_args[0] == "lift":  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)

                return ": this is Coconut's own lift, and Haskell's is in prelude.Control.Monad.Trans.Class (from ... import \\lift)"  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                _coconut_match_check_0 = False  #62 (line in Coconut source)
                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut_match_temp_0 == "function":  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)

                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut_match_temp_0 == "method":  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)

                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut_match_temp_0 == "partial":  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)

                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut_match_temp_0 == "builtin_function_or_method":  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)

                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut_match_temp_0 == "type":  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)

            if _coconut_match_check_0:  #62 (line in Coconut source)

                return "; is it missing its arguments? (To await a function, for the reader monad, use await among(f).)"  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #64 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                name = _coconut_match_set_name_name  #64 (line in Coconut source)
                if (hasattr)(getattr(_builtins, name, None), "__iter__"):  #66 (line in Coconut source)

                    return f"; use await among(xs), if this is the {name} monad"  #67 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)

                return ", which only actions can be used in"  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _await_hint', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




class _Block(_coconut.NamedTuple("_Block", [("start", '_coconut.typing.Callable[[], T.Any]'), ("finish", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #71 (line in Coconut source)
    """
    A do block: start() begins it afresh, as a coroutine or a generator, and
    finish turns what it returns into an action.
    """  #75 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('start', 'finish')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        start: _coconut.typing.Callable[[], T.Any]  #71 (line in Coconut source)
        finish: _coconut.typing.Callable[[T.Any], T.Any]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, finish,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

    def replay(self, history: T.Tuple[T.Any, ...]) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[bool, T.Any])]):  #77 (line in Coconut source)
        """
        Start the block afresh and send it the results in history, which is
        a linked list, (last, (the one before, ...)), so that a long block
        doesn't copy it for every await.
        """  #82 (line in Coconut source)
        gen = self.start()  #83 (line in Coconut source)
        results = [*unfold(lambda rest: rest or None, history),]  #84 (line in Coconut source)
        return (  #85 (line in Coconut source)
            gen,  #86 (line in Coconut source)
            reduce(lambda _, x: _advance(gen, x), reversed(results), _advance(gen, None)))  #87 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def run(self) -> T.Any:  #90 (line in Coconut source)
        """The block as a single action."""  #91 (line in Coconut source)
        gen, step = self.replay(())  #92 (line in Coconut source)
        return _coconut_tail_call_of(_continue)(self, (), gen, step)  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'finish'))  #93 (line in Coconut source)

def _check_ending(last: T.Any, val: T.Any) -> None:  #96 (line in Coconut source)
    """Explain the mistake of ending a block with a plain value (which can't be recognized in every monad)."""  #97 (line in Coconut source)
    if (isinstance)(last, Monadic) and not (  #98 (line in Coconut source)
        (isinstance)(last, Polymorphic) or  #99 (line in Coconut source)
        (isinstance)(val, Monadic) or  #100 (line in Coconut source)
        (defines)(val, "__bind__")):  #101 (line in Coconut source)
        raise TypeError(  #103 (line in Coconut source)
            f"a do block has to end in an action, like the {type(last).__name__} before it, but this one returned "  #104 (line in Coconut source)
            + f"{val!r}; to give back a plain value, return pure(value)")  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_ending)  #96 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _unmatched(err: MatchError, last: T.Any) -> T.Any:  #109 (line in Coconut source)
        """What a block does if the result of the action last doesn't match its pattern, which is to fail."""  #109 (line in Coconut source)

        _coconut_case_last_0 = last  #112 (line in Coconut source)
        if (isinstance)(_coconut_case_last_0, Polymorphic) or type(_coconut_case_last_0) in (list, tuple) or (defines)(_coconut_case_last_0, "__fail__"):  #115 (line in Coconut source)
            return (asTypeOf)(fail(f"Pattern match failure in a do block: {err}"), _coconut_case_last_0)  #119 (line in Coconut source)
        raise err  #121 (line in Coconut source)


# the actions whose result is already there:
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 err, last', {"err": 'MatchError', "last": 'T.Any', "return": 'T.Any'})  #109 (line in Coconut source)
    def _unmatched(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """What a block does if the result of the action last doesn't match its pattern, which is to fail."""  #109 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("last" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #112 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("last")  #112 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2  #112 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_temp_3  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                err = _coconut_match_set_name_err  #112 (line in Coconut source)
                last = _coconut_match_set_name_last  #112 (line in Coconut source)
                if (isinstance)(last, Polymorphic) or type(last) in (list, tuple) or (defines)(last, "__fail__"):  #115 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(fail(f"Pattern match failure in a do block: {err}"), last)  #119 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_1 = False  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("err" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_args[0]  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                err = _coconut_match_set_name_err  #120 (line in Coconut source)

                raise err  #121 (line in Coconut source)




        if _coconut_match_check_1 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unmatched', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




_HOLDING = (Just, Right)  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _continue(  #128 (line in Coconut source)
    block: _Block,  #129 (line in Coconut source)
    history: T.Tuple[T.Any, ...],  #130 (line in Coconut source)
    gen: T.Any,  #131 (line in Coconut source)
    step: (_coconut.typing.Tuple[bool, T.Any]),  #132 (line in Coconut source)
    last: T.Any=None  #133 (line in Coconut source)
    ) -> T.Any:  #134 (line in Coconut source)
    while True:  #128 (line in Coconut source)
        running, found = step  #135 (line in Coconut source)
        if not running:  #136 (line in Coconut source)
            result = block.finish(found)  #137 (line in Coconut source)
            _check_ending(last, result)  #138 (line in Coconut source)
            if (isinstance)(last, _HOLDING):  #139 (line in Coconut source)
                return _coconut_tail_call_of((asTypeOf))(result, last)  #139 (line in Coconut source)
            return result  #139 (line in Coconut source)
        if (_coconut.isinstance)(found, MatchError):  #140 (line in Coconut source)
            return _coconut_tail_call_of(_unmatched)(found, last)  #141 (line in Coconut source)
        val = (asTypeOf)(found, last) if (isinstance)(last, _HOLDING) else found  #142 (line in Coconut source)
        if (isinstance)(val, _HOLDING):  #143 (line in Coconut source)
            # binding these is only passing on what's inside, which a loop (this
            #  is a tail call) does in less time than bind, and without its stack
            try:  #146 (line in Coconut source)
                _coconut_tre_check_0 = _continue is _coconut_recursive_func_0  #146 (line in Coconut source)
            except _coconut.NameError:  #146 (line in Coconut source)
                _coconut_tre_check_0 = False  #146 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #146 (line in Coconut source)
                (block, history, gen, step, last,) = (block, (val[0], history), gen, _advance(gen, val[0]), val,)  #146 (line in Coconut source)
                continue  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                return _coconut_tail_call_of(_continue)(block, (val[0], history), gen, _advance(gen, val[0]), val)  #146 (line in Coconut source)

        resumed = [False,]  #147 (line in Coconut source)
        # (a lambda, since making a function with annotations for every await would be slow)
        return _coconut_tail_call_of((bind))(val, (lambda x: _resume(block, (x, history), gen, resumed, val)))  #149 (line in Coconut source)
        return None  #128 (line in Coconut source)


_coconut_recursive_func_0 = _continue  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #128 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _resume(  #152 (line in Coconut source)
    block: _Block,  #153 (line in Coconut source)
    history: T.Tuple[T.Any, ...],  #154 (line in Coconut source)
    gen: T.Any,  #155 (line in Coconut source)
    resumed: T.List[bool],  #156 (line in Coconut source)
    last: T.Any  #157 (line in Coconut source)
    ) -> T.Any:  #158 (line in Coconut source)
    """
    What a block does after the action last, with its result at the front of
    history. The first time, gen can just go on; if a monad uses its
    continuation again (as the list monad does), a fresh copy is replayed.
    """  #163 (line in Coconut source)
    if not resumed[0]:  #164 (line in Coconut source)
        resumed[0] = True  # NOQA (tracking whether gen has been resumed yet)  #165 (line in Coconut source)
        return _coconut_tail_call_of(_continue)(block, history, gen, _advance(gen, history[0]), last)  #166 (line in Coconut source)
    fresh_gen, fresh_step = block.replay(history)  #167 (line in Coconut source)
    return _coconut_tail_call_of(_continue)(block, history, fresh_gen, fresh_step, last)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #152 (line in Coconut source)


@memoize(4096)  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
def _null_of(annotation: T.Any, module: str) -> T.Any:  #172 (line in Coconut source)
    """An action of the monad that a block's annotation says it's in, or None if it doesn't."""  #173 (line in Coconut source)
    from prelude.util import unalias  #174 (line in Coconut source)
    try:  #175 (line in Coconut source)
        written = (  #176 (line in Coconut source)
            eval(annotation, vars(_sys.modules[module])) if (_coconut.isinstance)(annotation, str)  #177 (line in Coconut source)
            else annotation)  #178 (line in Coconut source)
        tp = unalias(written)  #180 (line in Coconut source)
        monad = (tp if (__coconut_none_coalesce_2__ := T.get_origin(tp)) is None else __coconut_none_coalesce_2__)  #181 (line in Coconut source)
        if (  #182 (line in Coconut source)
            not (_coconut.isinstance)(monad, type)  #183 (line in Coconut source)
            or not issubclass(monad, Monadic)  #184 (line in Coconut source)
            or issubclass(monad, Polymorphic)):  #185 (line in Coconut source)
            return None  #187 (line in Coconut source)
        return method(monad, "__pure__")(None)  #188 (line in Coconut source)
    except Exception:  #189 (line in Coconut source)
        # (a type that's only known inside of a function, or to a type checker, or that isn't a monad after all)
        return None  #191 (line in Coconut source)



@_coconut_tco  #194 (line in Coconut source)
def _in_its_monad(block: T.Any, action: T.Any) -> T.Any:  #194 (line in Coconut source)
    """
    What a block comes to, as an action of the monad in its annotation, if it's one that could be
    in several: pure(x), or what starts with ask or get.
    """  #198 (line in Coconut source)
    if not (isinstance)(action, (Polymorphic, Generalizable)):  #199 (line in Coconut source)
        return action  #200 (line in Coconut source)
    # (masked, or an exception from another thread could be taken for a wrong annotation)
    null = _masked(lambda: _null_of(block.__annotations__.get("return"), block.__module__))  #202 (line in Coconut source)
    if null is None:  #203 (line in Coconut source)
        return action  #203 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(action, null)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_its_monad)  #194 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _do_binds(monads: T.List[T.Any], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #206 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((monads,)))  #208 (line in Coconut source)
        if _coconut.isinstance(monads, _coconut.abc.Sequence) and _coconut.len(monads) == 0:  #208 (line in Coconut source)
            return func()  #208 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((monads,)))  #209 (line in Coconut source)
        if _coconut.isinstance(monads, _coconut.abc.Sequence) and _coconut.len(monads) >= 1:  #209 (line in Coconut source)
            m = monads[0]  # pyright: ignore[reportGeneralTypeIssues]  #209 (line in Coconut source)
            ms = _coconut.list(monads)[1:]  #209 (line in Coconut source)
            return (bind)(m, (lambda x: _do_binds(ms, _coconut_partial(func, x))))  #209 (line in Coconut source)


        raise _coconut.NotImplementedError  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('1 monads, func', {"monads": 'T.List[T.Any]', "func": '_coconut.typing.Callable[..., T.Any]', "return": 'T.Any'})  #206 (line in Coconut source)
    def _do_binds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
        if not _coconut_match_check_2:  #208 (line in Coconut source)
            if not TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #208 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #208 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #208 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 0):  #208 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_2 = True  #208 (line in Coconut source)
                if _coconut_match_check_2:  #208 (line in Coconut source)
                    func = _coconut_match_set_name_func  #208 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #208 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], func)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)

                    return _coconut_tail_call_of(func)()  #208 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #209 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #209 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 1):  #209 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_6[0]  #209 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7  #209 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_6)[1:]  #209 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_8  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_2 = True  #209 (line in Coconut source)
                if _coconut_match_check_2:  #209 (line in Coconut source)
                    m = _coconut_match_set_name_m  #209 (line in Coconut source)
                    ms = _coconut_match_set_name_ms  #209 (line in Coconut source)
                    func = _coconut_match_set_name_func  #209 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #209 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([m] + ms, func)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(m, (lambda x: _do_binds(ms, _coconut_partial(func, x))))  #209 (line in Coconut source)



        if _coconut_match_check_2 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _do_binds', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




if TYPE_CHECKING:  #212 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #212 (line in Coconut source)
    _coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #212 (line in Coconut source)
    @_coconut.typing.overload  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def do(block: _coconut.typing.Callable[_coconut_typevar_P_0, T.Coroutine[T.Any, T.Any, _coconut_typevar_M_0]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, _coconut_typevar_M_0]:  #212 (line in Coconut source)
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
    against its return type, which also says what monad the block is in if
    its actions could be in several, as ask, get, and pure(x) can.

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
    """  #212 (line in Coconut source)

        if _inspect.iscoroutinefunction(block):  #253 (line in Coconut source)
            raise _coconut.NotImplementedError  #253 (line in Coconut source)
        if _inspect.isgeneratorfunction(block):  #259 (line in Coconut source)
            raise _coconut.NotImplementedError  #259 (line in Coconut source)
        raise TypeError(  #267 (line in Coconut source)
            "do takes an async function, a generator function, or a list of monads and a function")  #268 (line in Coconut source)


    @_coconut.typing.overload  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def do(block: _coconut.typing.Callable[_coconut_typevar_P_0, T.Generator[T.Any, T.Any, T.Any]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, T.Any]:  #212 (line in Coconut source)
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
    against its return type, which also says what monad the block is in if
    its actions could be in several, as ask, get, and pure(x) can.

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
    """  #212 (line in Coconut source)

        if _inspect.iscoroutinefunction(block):  #253 (line in Coconut source)
            raise _coconut.NotImplementedError  #253 (line in Coconut source)
        if _inspect.isgeneratorfunction(block):  #259 (line in Coconut source)
            raise _coconut.NotImplementedError  #259 (line in Coconut source)
        raise TypeError(  #267 (line in Coconut source)
            "do takes an async function, a generator function, or a list of monads and a function")  #268 (line in Coconut source)


    @_coconut.typing.overload  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def do(block: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #212 (line in Coconut source)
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
    against its return type, which also says what monad the block is in if
    its actions could be in several, as ask, get, and pure(x) can.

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
    """  #212 (line in Coconut source)

        monads = block  #265 (line in Coconut source)
        return _do_binds(list(monads), func)  #265 (line in Coconut source)
        raise TypeError(  #267 (line in Coconut source)
            "do takes an async function, a generator function, or a list of monads and a function")  #268 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def do(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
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
    against its return type, which also says what monad the block is in if
    its actions could be in several, as ask, get, and pure(x) can.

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
    """  #212 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params(('0 block', '0 monads, func', '0 *_coconut_match_args'))  #212 (line in Coconut source)
    def do(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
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
    against its return type, which also says what monad the block is in if
    its actions could be in several, as ask, get, and pure(x) can.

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
    """  #212 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_3:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #253 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_9  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_3 = True  #253 (line in Coconut source)
            if _coconut_match_check_3:  #253 (line in Coconut source)
                block = _coconut_match_set_name_block  #253 (line in Coconut source)
                if _inspect.iscoroutinefunction(block):  #253 (line in Coconut source)

                    return _coconut_tail_call_of(_functools.wraps(block))(  #254 (line in Coconut source)
                        lambda *args, **kwargs: _in_its_monad(  #255 (line in Coconut source)
                            block, _Block(_coconut_partial(block, *args, **kwargs), ident).run()))  #256 (line in Coconut source)
                else:  #253 (line in Coconut source)
                    _coconut_match_check_3 = False  #253 (line in Coconut source)

        if not _coconut_match_check_3:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("block" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("block")  #259 (line in Coconut source)
                _coconut_match_set_name_block = _coconut_match_temp_10  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_3 = True  #259 (line in Coconut source)
            if _coconut_match_check_3:  #259 (line in Coconut source)
                block = _coconut_match_set_name_block  #259 (line in Coconut source)
                if _inspect.isgeneratorfunction(block):  #259 (line in Coconut source)

                    return _coconut_tail_call_of(_functools.wraps(block))(  #260 (line in Coconut source)
                        lambda *args, **kwargs: _in_its_monad(  #261 (line in Coconut source)
                            block, _Block(_coconut_partial(block, *args, **kwargs), pure).run()))  #262 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut_match_check_3 = False  #259 (line in Coconut source)

        if not _coconut_match_check_3:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("monads" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("monads")  #265 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #265 (line in Coconut source)
                _coconut_match_set_name_monads = _coconut_match_temp_11  #265 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_3 = True  #265 (line in Coconut source)
            if _coconut_match_check_3:  #265 (line in Coconut source)
                monads = _coconut_match_set_name_monads  #265 (line in Coconut source)
                func = _coconut_match_set_name_func  #265 (line in Coconut source)

                return _coconut_tail_call_of(_do_binds)(list(monads), func)  #265 (line in Coconut source)

        if not _coconut_match_check_3:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                _coconut_match_check_3 = True  #266 (line in Coconut source)
            if _coconut_match_check_3:  #266 (line in Coconut source)

                raise TypeError(  #267 (line in Coconut source)
                    "do takes an async function, a generator function, or a list of monads and a function")  #268 (line in Coconut source)



        if _coconut_match_check_3 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def do[M, **P]', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




class _Among(_coconut.NamedTuple("_Among", [("monad", 'T.Any')])):  #272 (line in Coconut source)
    """What among returns: something to await that isn't Monadic itself."""  #273 (line in Coconut source)

    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('monad',)  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        monad: T.Any  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (monad,) = _coconut.data_field_getters(1)  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, T.Any]:  #275 (line in Coconut source)
        return (yield self.monad)  #276 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('monad',))  #276 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #279 (line in Coconut source)

def among(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.Awaitable[_coconut_typevar_A_0]:  #279 (line in Coconut source)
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
    """  #291 (line in Coconut source)
    return _Among(xs)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(among)  #279 (line in Coconut source)


__all__ = ["do", "among"]  #295 (line in Coconut source)
