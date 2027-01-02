#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6b311f66

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.LaTeX.Base.Class (the HaTeX package): makes commands and environments
that the package doesn't have.

    render(comm1("heading", "One & ", emph("two")))
    # '\\heading{One \\& \\emph{two}}'

Everything that takes LaTeX takes strs (which are escaped), numbers, LaTeX,
or actions that write LaTeX (LaTeXTs), which make it into an action too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeXC  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXBraces  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXCommS  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEnv  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftL  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import toLaTeXC  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #30 (line in Coconut source)


#: what can be inside of LaTeX, and what can be inside of an action that writes it
if TYPE_CHECKING:  #34 (line in Coconut source)
    Inline = _coconut.TypeAliasType("Inline", '_coconut.typing.Union[str, int, float, LaTeX]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Inline = _coconut_type_alias('Inline', '_coconut.typing.Union[str, int, float, LaTeX]', _coconut.globals())  #34 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    Inside = _coconut.TypeAliasType("Inside", '_coconut.typing.Union[Inline, LaTeXT[T.Any, T.Any]]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Inside = _coconut_type_alias('Inside', '_coconut.typing.Union[Inline, LaTeXT[T.Any, T.Any]]', _coconut.globals())  #35 (line in Coconut source)



class Command(T.Protocol):  #38 (line in Coconut source)
    """A function from what's inside to LaTeX, or to an action, if there are any inside."""  #39 (line in Coconut source)

    @T.overload  #41 (line in Coconut source)
    def __call__(self, *ls: Inline) -> LaTeX:  # type: ignore[reportOverlappingOverload]  #42 (line in Coconut source)
        ...  # type: ignore[reportOverlappingOverload]  #42 (line in Coconut source)


    @T.overload  #44 (line in Coconut source)
    def __call__(self, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #45 (line in Coconut source)
        ...  #45 (line in Coconut source)


    @T.overload  #47 (line in Coconut source)
    def __call__(self, *ls: _coconut.typing.Union[Inline, LaTeXC]) -> T.Any:  #48 (line in Coconut source)
        ...  #48 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #48 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)

class Command2(T.Protocol):  #51 (line in Coconut source)
    """The same, for two things."""  #52 (line in Coconut source)

    @T.overload  #54 (line in Coconut source)
    def __call__(self, l1: Inline, l2: Inline, /) -> LaTeX:  # type: ignore[reportOverlappingOverload]  #55 (line in Coconut source)
        ...  # type: ignore[reportOverlappingOverload]  #55 (line in Coconut source)


    @T.overload  #57 (line in Coconut source)
    def __call__(self, l1: Inside, l2: Inside, /) -> LaTeXT[T.Any, Unit]:  #58 (line in Coconut source)
        ...  #58 (line in Coconut source)


    @T.overload  #60 (line in Coconut source)
    def __call__(self, l1: _coconut.typing.Union[Inline, LaTeXC], l2: _coconut.typing.Union[Inline, LaTeXC], /) -> T.Any:  #61 (line in Coconut source)
        ...  #61 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #61 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def fromLaTeX(l: _coconut.typing.Union[Inline, LaTeXC]) -> T.Any:  #64 (line in Coconut source)
    """
    fromLaTeX :: LaTeXC l => LaTeX -> l
    -- LaTeX from a str, a number, or LaTeX, which goes anywhere an action that writes
    --  it does, such as at the end of a do block; an action stays as it is
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(toLaTeXC)(l)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLaTeX)  #64 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut.typing.overload  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def liftL2(func: _coconut.typing.Callable[[LaTeX, LaTeX], LaTeX], l1: Inline, l2: Inline) -> LaTeX:  #73 (line in Coconut source)
        """
    liftL2 :: LaTeXC l => (LaTeX -> LaTeX -> LaTeX) -> l -> l -> l
    """  #73 (line in Coconut source)

        return liftLN(func, l1, l2)  #83 (line in Coconut source)


    @_coconut.typing.overload  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def liftL2(func: _coconut.typing.Callable[[LaTeX, LaTeX], LaTeX], l1: Inside, l2: Inside) -> LaTeXT[T.Any, Unit]:  #73 (line in Coconut source)
        """
    liftL2 :: LaTeXC l => (LaTeX -> LaTeX -> LaTeX) -> l -> l -> l
    """  #73 (line in Coconut source)

        return liftLN(func, l1, l2)  #83 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def liftL2(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    liftL2 :: LaTeXC l => (LaTeX -> LaTeX -> LaTeX) -> l -> l -> l
    """  #73 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('0 func, l1, l2')  #73 (line in Coconut source)
    def liftL2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    liftL2 :: LaTeXC l => (LaTeX -> LaTeX -> LaTeX) -> l -> l -> l
    """  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("l1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("l2" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #83 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("l1")  #83 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("l2")  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #83 (line in Coconut source)
                _coconut_match_set_name_l1 = _coconut_match_temp_1  #83 (line in Coconut source)
                _coconut_match_set_name_l2 = _coconut_match_temp_2  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                func = _coconut_match_set_name_func  #83 (line in Coconut source)
                l1 = _coconut_match_set_name_l1  #83 (line in Coconut source)
                l2 = _coconut_match_set_name_l2  #83 (line in Coconut source)

                return _coconut_tail_call_of(liftLN)(func, l1, l2)  #83 (line in Coconut source)



        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftL2', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




@_coconut_tco  #86 (line in Coconut source)
def liftLN(func: _coconut.typing.Callable[..., LaTeX], *ls: Inside) -> T.Any:  #86 (line in Coconut source)
    """
    liftL3, liftL4, ..., liftL9
    -- a function of any number of pieces of LaTeX, for strs and actions too
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(lambda ls: func(*ls), ls)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftLN)  #86 (line in Coconut source)


liftL3 = liftL4 = liftL5 = liftL6 = liftL7 = liftL8 = liftL9 = liftLN  #94 (line in Coconut source)


# Commands:


@_coconut_tco  #100 (line in Coconut source)
def fixComm(name: str, ls: _coconut.typing.Iterable[T.Any]) -> T.Any:  #100 (line in Coconut source)
    """
    fixComm :: LaTeXC l => String -> [l] -> l
    -- a command with these arguments, each in braces
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(lambda ls: TeXComm(name, tuple(map(FixArg, ls))), ls)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixComm)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def optFixComm(name: str, n: int, ls: _coconut.typing.Iterable[T.Any]) -> T.Any:  #108 (line in Coconut source)
    """
    optFixComm :: LaTeXC l => String -> Int -> [l] -> l
    -- a command whose first n arguments are optional ones
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(  #113 (line in Coconut source)
        lambda ls: TeXComm(name, (*map(OptArg, ls[:n]), *map(FixArg, ls[n:]))), ls)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optFixComm)  #108 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def comm0(name: str) -> LaTeX:  #118 (line in Coconut source)
    """
    comm0 :: LaTeXC l => String -> l
    -- a command without arguments, which is followed by {}
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)(name, ())  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(comm0)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def commS(name: str) -> LaTeX:  #126 (line in Coconut source)
    r"""
    commS :: LaTeXC l => String -> l
    -- a command without arguments, and with nothing after it: commS("item ")
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(TeXCommS)(name)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commS)  #126 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut.typing.overload  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def comm1(name: str, *ls: Inline) -> LaTeX:  #134 (line in Coconut source)
        """
    comm1 :: LaTeXC l => String -> l -> l
    -- a command with one argument. (If you give it more than one thing, they
    --  go one after the other)
    """  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
    @_coconut.typing.overload  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def comm1(name: str, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #134 (line in Coconut source)
        """
    comm1 :: LaTeXC l => String -> l -> l
    -- a command with one argument. (If you give it more than one thing, they
    --  go one after the other)
    """  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def comm1(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    comm1 :: LaTeXC l => String -> l -> l
    -- a command with one argument. (If you give it more than one thing, they
    --  go one after the other)
    """  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('0 name, *ls')  #134 (line in Coconut source)
    def comm1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    comm1 :: LaTeXC l => String -> l -> l
    -- a command with one argument. (If you give it more than one thing, they
    --  go one after the other)
    """  #134 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #142 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #142 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_3  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                name = _coconut_match_set_name_name  #142 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #142 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(lambda l: TeXComm(name, (FixArg(l),)), *ls)  #142 (line in Coconut source)



        if _coconut_match_check_1 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def comm1', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




def command(name: str) -> Command:  #145 (line in Coconut source)
    """comm1, as a function of only what's inside."""  #146 (line in Coconut source)
    return T.cast(Command, _coconut_partial(comm1, name))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command)  #145 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def commN(name: str, *ls: Inside) -> T.Any:  #150 (line in Coconut source)
    """
    comm2, comm3, ..., comm9
    -- a command with any number of arguments
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(fixComm)(name, ls)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commN)  #150 (line in Coconut source)


comm2 = comm3 = comm4 = comm5 = comm6 = comm7 = comm8 = comm9 = commN  #158 (line in Coconut source)


def command2(name: str) -> Command2:  #161 (line in Coconut source)
    """comm2, as a function of only the arguments."""  #162 (line in Coconut source)
    return T.cast(Command2, _coconut_partial(commN, name))  #163 (line in Coconut source)


# Environments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command2)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def fixEnv(name: str, args: _coconut.typing.Sequence[T.Any], *ls: Inside) -> T.Any:  #169 (line in Coconut source)
    """
    fixEnv :: LaTeXC l => String -> [l] -> l -> l
    -- an environment with these arguments, each in braces, and whatever else in it
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(  #174 (line in Coconut source)
        lambda ls: TeXEnv(  #175 (line in Coconut source)
            name, tuple(map(FixArg, ls[:len(args)])), joined(ls[len(args):])),  #176 (line in Coconut source)
        (*args, *ls))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixEnv)  #169 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut.typing.overload  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def env0(name: str, *ls: Inline) -> LaTeX:  #182 (line in Coconut source)
        """
    env0 :: LaTeXC l => String -> l -> l
    -- an environment without arguments
    """  #182 (line in Coconut source)

        return liftL(_coconut_partial(TeXEnv, name, ()), *ls)  #189 (line in Coconut source)


    @_coconut.typing.overload  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def env0(name: str, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #182 (line in Coconut source)
        """
    env0 :: LaTeXC l => String -> l -> l
    -- an environment without arguments
    """  #182 (line in Coconut source)

        return liftL(_coconut_partial(TeXEnv, name, ()), *ls)  #189 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def env0(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """
    env0 :: LaTeXC l => String -> l -> l
    -- an environment without arguments
    """  #182 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('0 name, *ls')  #182 (line in Coconut source)
    def env0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """
    env0 :: LaTeXC l => String -> l -> l
    -- an environment without arguments
    """  #182 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        if not _coconut_match_check_2:  #189 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #189 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #189 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_4  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                name = _coconut_match_set_name_name  #189 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #189 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(_coconut_partial(TeXEnv, name, ()), *ls)  #189 (line in Coconut source)



        if _coconut_match_check_2 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def env0', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




def environment(name: str) -> Command:  #192 (line in Coconut source)
    """env0, as a function of only what's inside."""  #193 (line in Coconut source)
    return T.cast(Command, _coconut_partial(env0, name))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(environment)  #192 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def envN(name: str, *ls: Inside) -> T.Any:  #197 (line in Coconut source)
    """
    env1, env2, ..., env9
    -- an environment with any number of arguments, before the last thing, which is inside
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(fixEnv)(name, ls[:-1], ls[-1])  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envN)  #197 (line in Coconut source)


env1 = env2 = env3 = env4 = env5 = env6 = env7 = env8 = env9 = envN  #205 (line in Coconut source)


# Other pieces:


#: braces :: LaTeXC l => l -> l -- something in braces, which aren't shown
braces: Command = T.cast(Command, _coconut_partial(liftL, TeXBraces))  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)

#: squareBraces :: LaTeXC l => l -> l
squareBraces: Command = T.cast(  #215 (line in Coconut source)
    Command, _coconut_lambda_partial(liftL, lambda l: joined([TeXRaw("["), l, TeXRaw("]")])))  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def raw(text: str) -> LaTeX:  #220 (line in Coconut source)
    """
    raw :: LaTeXC l => Text -> l
    -- text that's LaTeX already, so that it isn't escaped
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(TeXRaw)(text)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #220 (line in Coconut source)


__all__ = [  #228 (line in Coconut source)
    "braces",  #229 (line in Coconut source)
    "comm0",  #230 (line in Coconut source)
    "comm1",  #231 (line in Coconut source)
    "comm2",  #232 (line in Coconut source)
    "comm3",  #233 (line in Coconut source)
    "comm4",  #234 (line in Coconut source)
    "comm5",  #235 (line in Coconut source)
    "comm6",  #236 (line in Coconut source)
    "comm7",  #237 (line in Coconut source)
    "comm8",  #238 (line in Coconut source)
    "comm9",  #239 (line in Coconut source)
    "Command",  #240 (line in Coconut source)
    "command",  #241 (line in Coconut source)
    "command2",  #242 (line in Coconut source)
    "Command2",  #243 (line in Coconut source)
    "commN",  #244 (line in Coconut source)
    "commS",  #245 (line in Coconut source)
    "env0",  #246 (line in Coconut source)
    "env1",  #247 (line in Coconut source)
    "env2",  #248 (line in Coconut source)
    "env3",  #249 (line in Coconut source)
    "env4",  #250 (line in Coconut source)
    "env5",  #251 (line in Coconut source)
    "env6",  #252 (line in Coconut source)
    "env7",  #253 (line in Coconut source)
    "env8",  #254 (line in Coconut source)
    "env9",  #255 (line in Coconut source)
    "environment",  #256 (line in Coconut source)
    "envN",  #257 (line in Coconut source)
    "fixComm",  #258 (line in Coconut source)
    "fixEnv",  #259 (line in Coconut source)
    "fromLaTeX",  #260 (line in Coconut source)
    "Inline",  #261 (line in Coconut source)
    "Inside",  #262 (line in Coconut source)
    "LaTeXC",  #263 (line in Coconut source)
    "liftL",  #264 (line in Coconut source)
    "liftL2",  #265 (line in Coconut source)
    "liftL3",  #266 (line in Coconut source)
    "liftL4",  #267 (line in Coconut source)
    "liftL5",  #268 (line in Coconut source)
    "liftL6",  #269 (line in Coconut source)
    "liftL7",  #270 (line in Coconut source)
    "liftL8",  #271 (line in Coconut source)
    "liftL9",  #272 (line in Coconut source)
    "liftListL",  #273 (line in Coconut source)
    "liftLN",  #274 (line in Coconut source)
    "optFixComm",  #275 (line in Coconut source)
    "raw",  #276 (line in Coconut source)
    "squareBraces"]  #277 (line in Coconut source)
