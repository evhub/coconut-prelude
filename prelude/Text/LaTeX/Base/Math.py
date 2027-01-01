#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fb24bc0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Math.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.LaTeX.Base.Math: mathematical LaTeX, which prelude.Text.LaTeX.Packages.AMSMath
has too. LaTeX has Python's arithmetic, and the functions of numbers, so that

    math(sin(x) ** 2 + cos(x) ** 2 == 1)

is almost right: == compares, as always, so that's `equals`, as in
math((sin(x) ** 2 + cos(x) ** 2) `equals` 1). In Haskell, it's (=:).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Data.Maybe import maybe  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Command  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Command2  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inside  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import comm0  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command2  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import commS  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import environment  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Dollar  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Square  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXBraces  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXCommS  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXMath  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftL  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import toLaTeXC  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #42 (line in Coconut source)


# Math in text:


#: math, mathDisplay :: LaTeXC l => l -> l -- between $ and $, or \\[ and \\], in lines of its own
math: Command = T.cast(Command, _coconut_partial(liftL, _coconut_partial(TeXMath, Dollar())))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
mathDisplay: Command = T.cast(Command, _coconut_partial(liftL, _coconut_partial(TeXMath, Square())))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

#: equation, equation_ :: LaTeXC l => l -> l -- with a number, and without one
equation = environment("equation")  #53 (line in Coconut source)
equation_ = environment("equation*")  #54 (line in Coconut source)

#: nonumber :: LaTeXC l => l
nonumber = comm0("nonumber")  #57 (line in Coconut source)


# Brackets that are as big as what's between them:


@_coconut_tco  #63 (line in Coconut source)
def _delimited(start: _coconut.typing.Sequence[LaTeX], end: _coconut.typing.Sequence[LaTeX], *ls: Inside) -> T.Any:  #63 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(  #63 (line in Coconut source)
        joined, (TeXCommS("left"), *start, *ls, TeXCommS("right"), *end))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delimited)  #63 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut.typing.overload  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def autoBrackets(left: Inline, right: Inline, *ls: Inline) -> LaTeX:  #68 (line in Coconut source)
        """
    autoBrackets :: LaTeXC l => LaTeX -> LaTeX -> l -> l
    """  #68 (line in Coconut source)

        return _delimited([toLaTeXC(left),], [toLaTeXC(right),], *ls)  #74 (line in Coconut source)


    @_coconut.typing.overload  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def autoBrackets(left: Inline, right: Inline, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #68 (line in Coconut source)
        """
    autoBrackets :: LaTeXC l => LaTeX -> LaTeX -> l -> l
    """  #68 (line in Coconut source)

        return _delimited([toLaTeXC(left),], [toLaTeXC(right),], *ls)  #74 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def autoBrackets(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    autoBrackets :: LaTeXC l => LaTeX -> LaTeX -> l -> l
    """  #68 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('0 left, right, *ls')  #68 (line in Coconut source)
    def autoBrackets(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    autoBrackets :: LaTeXC l => LaTeX -> LaTeX -> l -> l
    """  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("right" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left")  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("right")  #74 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_0  #74 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_1  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                left = _coconut_match_set_name_left  #74 (line in Coconut source)
                right = _coconut_match_set_name_right  #74 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #74 (line in Coconut source)

                return _coconut_tail_call_of(_delimited)([toLaTeXC(left),], [toLaTeXC(right),], *ls)  #74 (line in Coconut source)



        if _coconut_match_check_0 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def autoBrackets', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




def _brackets(left: str, right: str) -> Command:  #77 (line in Coconut source)
    return T.cast(  #77 (line in Coconut source)
        Command, _coconut_partial(_delimited, [TeXRaw(left),], [TeXRaw(right),]))  #78 (line in Coconut source)


#: autoParens, autoSquareBrackets, autoBraces, autoAngleBrackets :: LaTeXC l => l -> l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_brackets)  #77 (line in Coconut source)


autoParens = _brackets("(", ")")  #83 (line in Coconut source)
autoSquareBrackets = _brackets("[", "]")  #84 (line in Coconut source)
autoBraces = _brackets(r"\{", r"\}")  #85 (line in Coconut source)
autoAngleBrackets = _brackets(r"\langle{}", r"\rangle{}")  #86 (line in Coconut source)

#: langle, rangle, ... :: LaTeXC l => l
langle = comm0("langle")  #89 (line in Coconut source)
rangle = comm0("rangle")  #90 (line in Coconut source)
lfloor = comm0("lfloor")  #91 (line in Coconut source)
rfloor = comm0("rfloor")  #92 (line in Coconut source)
lceil = comm0("lceil")  #93 (line in Coconut source)
rceil = comm0("rceil")  #94 (line in Coconut source)
dblPipe = comm0("|")  #95 (line in Coconut source)


# Superscripts and subscripts:


@_coconut_tco  #101 (line in Coconut source)
def _raised(mark: str, x: LaTeX, y: LaTeX) -> LaTeX:  #101 (line in Coconut source)
    return _coconut_tail_call_of(joined)([  #101 (line in Coconut source)
        TeXBraces(x), TeXRaw(mark), TeXBraces(y)])  #102 (line in Coconut source)


#: superscript :: LaTeXC l => l -> l -> l -- Haskell's (^:), which x ** y is too
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raised)  #101 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _coconut_lambda_0(x, y):  #108 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_raised("^", x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #108 (line in Coconut source)
    else:  #107 (line in Coconut source)
        @_coconut_tco  #107 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #108 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #107 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #107 (line in Coconut source)
                x = _coconut.unmatched  #108 (line in Coconut source)
                y = _coconut.unmatched  #108 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #107 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #107 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_2[1]  #107 (line in Coconut source)
            if _coconut_match_kwargs:  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
            x = _coconut_match_set_name_x  #107 (line in Coconut source)
            y = _coconut_match_set_name_y  #107 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #107 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
            return _coconut_tail_call_of(_raised)("^", x, y)  #108 (line in Coconut source)

    return _coconut_tail_call_of(liftListL)((((lambda _coconut_lambda_arg_0: ([(_raised("^", x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), (x, y))  #108 (line in Coconut source)

superscript: Command2 = T.cast(  #107 (line in Coconut source)
    Command2, (_coconut_lambda_0))  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

#: subscript :: LaTeXC l => l -> l -> l -- Haskell's (!:)
@_coconut_tco  #112 (line in Coconut source)
def _coconut_lambda_2(x, y):  #113 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_raised("_", x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #113 (line in Coconut source)
    else:  #112 (line in Coconut source)
        @_coconut_tco  #112 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #113 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #112 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #112 (line in Coconut source)
                x = _coconut.unmatched  #113 (line in Coconut source)
                y = _coconut.unmatched  #113 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #112 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #112 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_3[1]  #112 (line in Coconut source)
            if _coconut_match_kwargs:  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            x = _coconut_match_set_name_x  #112 (line in Coconut source)
            y = _coconut_match_set_name_y  #112 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
            return _coconut_tail_call_of(_raised)("_", x, y)  #113 (line in Coconut source)

    return _coconut_tail_call_of(liftListL)((((lambda _coconut_lambda_arg_0: ([(_raised("_", x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), (x, y))  #113 (line in Coconut source)

subscript: Command2 = T.cast(  #112 (line in Coconut source)
    Command2, (_coconut_lambda_2))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def scripts(x: Inline, below: Inline, above: Inline) -> LaTeX:  #117 (line in Coconut source)
        """
    (!^) :: LaTeXC l => l -> (l, l) -> l
    -- scripts(x, below, above) has both a subscript and a superscript
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def scripts(x: Inside, below: Inside, above: Inside) -> LaTeXT[T.Any, Unit]:  #117 (line in Coconut source)
        """
    (!^) :: LaTeXC l => l -> (l, l) -> l
    -- scripts(x, below, above) has both a subscript and a superscript
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def scripts(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    (!^) :: LaTeXC l => l -> (l, l) -> l
    -- scripts(x, below, above) has both a subscript and a superscript
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('0 x, below, above')  #117 (line in Coconut source)
    def scripts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    (!^) :: LaTeXC l => l -> (l, l) -> l
    -- scripts(x, below, above) has both a subscript and a superscript
    """  #117 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if not _coconut_match_check_1:  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("below" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("above" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("below")  #124 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("above")  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #124 (line in Coconut source)
                _coconut_match_set_name_below = _coconut_match_temp_5  #124 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_6  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                below = _coconut_match_set_name_below  #124 (line in Coconut source)
                above = _coconut_match_set_name_above  #124 (line in Coconut source)

                if TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(joined([  #125 (line in Coconut source)
                            _raised("_", x, below), TeXRaw("^"), TeXBraces(above)])) for [x, below, above] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #126 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    @_coconut_tco  #124 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #124 (line in Coconut source)
                    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
                        if TYPE_CHECKING:  #124 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut.unmatched  #124 (line in Coconut source)
                            _coconut_match_set_name_below = _coconut.unmatched  #124 (line in Coconut source)
                            _coconut_match_set_name_above = _coconut.unmatched  #124 (line in Coconut source)
                            x = _coconut.unmatched  #124 (line in Coconut source)
                            below = _coconut.unmatched  #124 (line in Coconut source)
                            above = _coconut.unmatched  #124 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #124 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, below, above))', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #124 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 3)):  #124 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, below, above))', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_below = _coconut_match_temp_7[1]  #124 (line in Coconut source)
                        _coconut_match_set_name_above = _coconut_match_temp_7[2]  #124 (line in Coconut source)
                        if _coconut_match_kwargs:  #124 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((x, below, above))', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
                        x = _coconut_match_set_name_x  #124 (line in Coconut source)
                        below = _coconut_match_set_name_below  #124 (line in Coconut source)
                        above = _coconut_match_set_name_above  #124 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #124 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, below, above))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
                        return _coconut_tail_call_of(joined)([  #125 (line in Coconut source)
                                _raised("_", x, below), TeXRaw("^"), TeXBraces(above)])  #126 (line in Coconut source)

                return _coconut_tail_call_of(liftListL)(  #124 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([(joined([  #125 (line in Coconut source)
                        _raised("_", x, below), TeXRaw("^"), TeXBraces(above)])) for [x, below, above] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), (x, below, above))  #126 (line in Coconut source)


        # Functions, which have a t before their names if Haskell has one with the same name already:



        if _coconut_match_check_1 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def scripts', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




tsin = comm0("sin")  #135 (line in Coconut source)
arcsin = comm0("arcsin")  #136 (line in Coconut source)
tcos = comm0("cos")  #137 (line in Coconut source)
arccos = comm0("arccos")  #138 (line in Coconut source)
ttan = comm0("tan")  #139 (line in Coconut source)
arctan = comm0("arctan")  #140 (line in Coconut source)
cot = comm0("cot")  #141 (line in Coconut source)
arccot = comm0("arccot")  #142 (line in Coconut source)
tsinh = comm0("sinh")  #143 (line in Coconut source)
tcosh = comm0("cosh")  #144 (line in Coconut source)
ttanh = comm0("tanh")  #145 (line in Coconut source)
coth = comm0("coth")  #146 (line in Coconut source)
sec = comm0("sec")  #147 (line in Coconut source)
csc = comm0("csc")  #148 (line in Coconut source)
texp = comm0("exp")  #149 (line in Coconut source)
tlog = comm0("log")  #150 (line in Coconut source)
ln = comm0("ln")  #151 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut.typing.overload  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def tsqrt(n: Maybe[Inline], *ls: Inline) -> LaTeX:  #154 (line in Coconut source)
        """
    tsqrt :: LaTeXC l => Maybe l -> l -> l
    -- a root, which can be another than the square one
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
    @_coconut.typing.overload  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def tsqrt(n: Maybe[Inline], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #154 (line in Coconut source)
        """
    tsqrt :: LaTeXC l => Maybe l -> l -> l
    -- a root, which can be another than the square one
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def tsqrt(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    tsqrt :: LaTeXC l => Maybe l -> l -> l
    -- a root, which can be another than the square one
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('0 n, *ls')  #154 (line in Coconut source)
    def tsqrt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    tsqrt :: LaTeXC l => Maybe l -> l -> l
    -- a root, which can be another than the square one
    """  #154 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        if not _coconut_match_check_2:  #161 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #161 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #161 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                n = _coconut_match_set_name_n  #161 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #161 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(  #161 (line in Coconut source)
                    lambda l: TeXComm("sqrt", (*maybe((), lambda n: (OptArg(toLaTeXC(n)),), n), FixArg(l))),  #162 (line in Coconut source)
                    *ls)  #163 (line in Coconut source)


        #: operatorname :: LaTeXC l => l -> l -- the name of a function that LaTeX doesn't know

        if _coconut_match_check_2 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tsqrt', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




operatorname = command("operatorname")  #168 (line in Coconut source)


# Sums, products, and integrals:


def _from_to(names: _coconut.typing.Sequence[str]) -> Command2:  #174 (line in Coconut source)
    """A symbol (the commands of these names) with something below it and above it."""  #175 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            above = below = _coconut.typing.cast(_coconut.typing.Any, None)  #176 (line in Coconut source)
        else:  #176 (line in Coconut source)
            try: above = _coconut_lambda_locals_0['above'] if 'above' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #176 (line in Coconut source)
            except _coconut.NameError: pass  #176 (line in Coconut source)
            try: below = _coconut_lambda_locals_0['below'] if 'below' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #176 (line in Coconut source)
            except _coconut.NameError: pass  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(joined([  #177 (line in Coconut source)
                    *map(TeXCommS, names),  #178 (line in Coconut source)
                    TeXRaw("_"),  #179 (line in Coconut source)
                    TeXBraces(below),  #180 (line in Coconut source)
                    TeXRaw("^"),  #181 (line in Coconut source)
                    TeXBraces(above)])) for [below, above] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #182 (line in Coconut source)
        else:  #176 (line in Coconut source)
            @_coconut_tco  #176 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_below = _coconut.unmatched  #176 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut.unmatched  #176 (line in Coconut source)
                    below = _coconut.unmatched  #176 (line in Coconut source)
                    above = _coconut.unmatched  #176 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((below, above))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #176 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((below, above))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_set_name_below = _coconut_match_temp_9[0]  #176 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_temp_9[1]  #176 (line in Coconut source)
                if _coconut_match_kwargs:  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((below, above))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                below = _coconut_match_set_name_below  #176 (line in Coconut source)
                above = _coconut_match_set_name_above  #176 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((below, above))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                return _coconut_tail_call_of(joined)([  #177 (line in Coconut source)
                        *map(TeXCommS, names),  #178 (line in Coconut source)
                        TeXRaw("_"),  #179 (line in Coconut source)
                        TeXBraces(below),  #180 (line in Coconut source)
                        TeXRaw("^"),  #181 (line in Coconut source)
                        TeXBraces(above)])  #182 (line in Coconut source)

        return _coconut_lambda_5  #176 (line in Coconut source)
    return T.cast(Command2, lambda below, above: liftListL(  #176 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(joined([  #177 (line in Coconut source)
            *map(TeXCommS, names),  #178 (line in Coconut source)
            TeXRaw("_"),  #179 (line in Coconut source)
            TeXBraces(below),  #180 (line in Coconut source)
            TeXRaw("^"),  #181 (line in Coconut source)
            TeXBraces(above)])) for [below, above] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: above, lambda: below, ))))), (below, above)))  #182 (line in Coconut source)


#: tsum, prod, ... :: LaTeXC l => l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_to)  #174 (line in Coconut source)


tsum = comm0("sum")  #189 (line in Coconut source)
prod = comm0("prod")  #190 (line in Coconut source)
coprod = comm0("coprod")  #191 (line in Coconut source)
bigcup = comm0("bigcup")  #192 (line in Coconut source)
bigcap = comm0("bigcap")  #193 (line in Coconut source)
integral = comm0("int")  #194 (line in Coconut source)
partial = comm0("partial")  #195 (line in Coconut source)
totald = command("mathrm")("d")  #196 (line in Coconut source)

#: sumFromTo, prodFromTo, ... :: LaTeXC l => l -> l -> l -- with what's below and above
sumFromTo = _from_to(["sum",])  #199 (line in Coconut source)
prodFromTo = _from_to(["prod",])  #200 (line in Coconut source)
coprodFromTo = _from_to(["coprod",])  #201 (line in Coconut source)
bigcupFromTo = _from_to(["bigcup",])  #202 (line in Coconut source)
bigcapFromTo = _from_to(["bigcap",])  #203 (line in Coconut source)
integralFromTo = _from_to(["int", "limits"])  #204 (line in Coconut source)


def _after(symbol: LaTeX) -> Command:  #207 (line in Coconut source)
    return T.cast(  #207 (line in Coconut source)
        Command, lambda *ls: liftListL(joined, (symbol, *ls)))  #208 (line in Coconut source)


#: partialOf, totaldOf :: LaTeXC l => l -> l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #207 (line in Coconut source)


partialOf = _after(partial)  #213 (line in Coconut source)
totaldOf = _after(totald)  #214 (line in Coconut source)


# Operators and relations, which are functions of two things, or of any number of them, to put
# between backticks or not: "x" `times` "y", or cdot("x", "y", "z")


def _symbol(symbol: LaTeX) -> Command:  #221 (line in Coconut source)
    return T.cast(  #221 (line in Coconut source)
        Command,  #222 (line in Coconut source)
        lambda *ls: liftListL(  #223 (line in Coconut source)
            joined, [l for i, x in enumerate(ls) for l in ((symbol, x) if i else (x,))]))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _infix(name: str) -> Command:  #229 (line in Coconut source)
    return _coconut_tail_call_of(_symbol)(comm0(name))  #229 (line in Coconut source)


#: frac :: LaTeXC l => l -> l -> l -- which x / y is too
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix)  #229 (line in Coconut source)


frac = command2("frac")  #233 (line in Coconut source)

#: plusMinus, minusPlus, ast, equals, ... -- Haskell's (+-), (-+), (*:), (=:), (<:), (<=:), (>:), and (>=:)
plusMinus = _infix("pm")  #236 (line in Coconut source)
minusPlus = _infix("mp")  #237 (line in Coconut source)
ast = _infix("ast")  #238 (line in Coconut source)
equals = _symbol(TeXRaw("="))  #239 (line in Coconut source)
lessThan = _symbol(TeXRaw("<"))  #240 (line in Coconut source)
atMost = _infix("leq")  #241 (line in Coconut source)
greaterThan = _symbol(TeXRaw(">"))  #242 (line in Coconut source)
atLeast = _infix("geq")  #243 (line in Coconut source)

#: notEquals -- Haskell's (/=:)
notEquals = _symbol(joined([commS("not"), TeXRaw("=")]))  #246 (line in Coconut source)

#: cdot, times, ... :: LaTeXC l => l -> l -> l
cdot = _infix("cdot")  #249 (line in Coconut source)
times = _infix("times")  #250 (line in Coconut source)
div_ = _infix("div")  #251 (line in Coconut source)
star = _infix("star")  #252 (line in Coconut source)
circ = _infix("circ")  #253 (line in Coconut source)
bullet = _infix("bullet")  #254 (line in Coconut source)
ll = _infix("ll")  #255 (line in Coconut source)
gg = _infix("gg")  #256 (line in Coconut source)
propto = _infix("propto")  #257 (line in Coconut source)
perp = _infix("perp")  #258 (line in Coconut source)
approx = _infix("approx")  #259 (line in Coconut source)
sim = _infix("sim")  #260 (line in Coconut source)
simeq = _infix("simeq")  #261 (line in Coconut source)
cong = _infix("cong")  #262 (line in Coconut source)
parallel = _infix("parallel")  #263 (line in Coconut source)
equiv = _infix("equiv")  #264 (line in Coconut source)
in_ = _infix("in")  #265 (line in Coconut source)
ni = _infix("ni")  #266 (line in Coconut source)
notin = _infix("notin")  #267 (line in Coconut source)
subset = _infix("subset")  #268 (line in Coconut source)
subseteq = _infix("subseteq")  #269 (line in Coconut source)
supset = _infix("supset")  #270 (line in Coconut source)
supseteq = _infix("supseteq")  #271 (line in Coconut source)
cap = _infix("cap")  #272 (line in Coconut source)
cup = _infix("cup")  #273 (line in Coconut source)
setminus = _infix("setminus")  #274 (line in Coconut source)
vee = _infix("vee")  #275 (line in Coconut source)
wedge = _infix("wedge")  #276 (line in Coconut source)
oplus = _infix("oplus")  #277 (line in Coconut source)
ominus = _infix("ominus")  #278 (line in Coconut source)
otimes = _infix("otimes")  #279 (line in Coconut source)
oslash = _infix("oslash")  #280 (line in Coconut source)
odot = _infix("odot")  #281 (line in Coconut source)
uplus = _infix("uplus")  #282 (line in Coconut source)


# Accents and fonts:


#: hat, tilde, ... :: LaTeXC l => l -> l
hat = command("hat")  #289 (line in Coconut source)
tilde = command("tilde")  #290 (line in Coconut source)
bar = command("bar")  #291 (line in Coconut source)
vec = command("vec")  #292 (line in Coconut source)
widehat = command("widehat")  #293 (line in Coconut source)
widetilde = command("widetilde")  #294 (line in Coconut source)
dot = command("dot")  #295 (line in Coconut source)
overline = command("overline")  #296 (line in Coconut source)
mathdefault = command("mathdefault")  #297 (line in Coconut source)
mathbf = command("mathbf")  #298 (line in Coconut source)
mathrm = command("mathrm")  #299 (line in Coconut source)
mathcal = command("mathcal")  #300 (line in Coconut source)
mathsf = command("mathsf")  #301 (line in Coconut source)
mathtt = command("mathtt")  #302 (line in Coconut source)
mathit = command("mathit")  #303 (line in Coconut source)


# Greek letters (those that end in u are uppercase):


#: alpha, beta, ... :: LaTeXC l => l
alpha = comm0("alpha")  #310 (line in Coconut source)
beta = comm0("beta")  #311 (line in Coconut source)
gamma = comm0("gamma")  #312 (line in Coconut source)
gammau = comm0("Gamma")  #313 (line in Coconut source)
delta = comm0("delta")  #314 (line in Coconut source)
deltau = comm0("Delta")  #315 (line in Coconut source)
epsilon = comm0("epsilon")  #316 (line in Coconut source)
varepsilon = comm0("varepsilon")  #317 (line in Coconut source)
zeta = comm0("zeta")  #318 (line in Coconut source)
eta = comm0("eta")  #319 (line in Coconut source)
theta = comm0("theta")  #320 (line in Coconut source)
vartheta = comm0("vartheta")  #321 (line in Coconut source)
thetau = comm0("Theta")  #322 (line in Coconut source)
iota = comm0("iota")  #323 (line in Coconut source)
kappa = comm0("kappa")  #324 (line in Coconut source)
lambda_ = comm0("lambda")  #325 (line in Coconut source)
lambdau = comm0("Lambda")  #326 (line in Coconut source)
mu = comm0("mu")  #327 (line in Coconut source)
nu = comm0("nu")  #328 (line in Coconut source)
xi = comm0("xi")  #329 (line in Coconut source)
xiu = comm0("Xi")  #330 (line in Coconut source)
pi_ = comm0("pi")  #331 (line in Coconut source)
varpi = comm0("varpi")  #332 (line in Coconut source)
piu = comm0("Pi")  #333 (line in Coconut source)
rho = comm0("rho")  #334 (line in Coconut source)
varrho = comm0("varrho")  #335 (line in Coconut source)
sigma = comm0("sigma")  #336 (line in Coconut source)
varsigma = comm0("varsigma")  #337 (line in Coconut source)
sigmau = comm0("Sigma")  #338 (line in Coconut source)
tau = comm0("tau")  #339 (line in Coconut source)
upsilon = comm0("upsilon")  #340 (line in Coconut source)
upsilonu = comm0("Upsilon")  #341 (line in Coconut source)
phi = comm0("phi")  #342 (line in Coconut source)
varphi = comm0("varphi")  #343 (line in Coconut source)
phiu = comm0("Phi")  #344 (line in Coconut source)
chi = comm0("chi")  #345 (line in Coconut source)
psi = comm0("psi")  #346 (line in Coconut source)
psiu = comm0("Psi")  #347 (line in Coconut source)
omega = comm0("omega")  #348 (line in Coconut source)
omegau = comm0("Omega")  #349 (line in Coconut source)


# Arrows and other symbols (a 2 is for two lines):


#: uparrow, downarrow, ... :: LaTeXC l => l
pm = comm0("pm")  #356 (line in Coconut source)
mp = comm0("mp")  #357 (line in Coconut source)
to = comm0("to")  #358 (line in Coconut source)
mapsto = comm0("mapsto")  #359 (line in Coconut source)
implies = comm0("implies")  #360 (line in Coconut source)
forall_ = comm0("forall")  #361 (line in Coconut source)
exists = comm0("exists")  #362 (line in Coconut source)
dagger = comm0("dagger")  #363 (line in Coconut source)
ddagger = comm0("ddagger")  #364 (line in Coconut source)
infty = comm0("infty")  #365 (line in Coconut source)
imath = comm0("imath")  #366 (line in Coconut source)
jmath = comm0("jmath")  #367 (line in Coconut source)
bot = comm0("bot")  #368 (line in Coconut source)
uparrow = comm0("uparrow")  #369 (line in Coconut source)
downarrow = comm0("downarrow")  #370 (line in Coconut source)
uparrow2 = comm0("Uparrow")  #371 (line in Coconut source)
downarrow2 = comm0("Downarrow")  #372 (line in Coconut source)
updownarrow = comm0("updownarrow")  #373 (line in Coconut source)
updownarrow2 = comm0("Updownarrow")  #374 (line in Coconut source)
leftarrow = comm0("leftarrow")  #375 (line in Coconut source)
rightarrow = comm0("rightarrow")  #376 (line in Coconut source)
leftrightarrow = comm0("leftrightarrow")  #377 (line in Coconut source)
leftrightarrow2 = comm0("Leftrightarrow")  #378 (line in Coconut source)
leftarrow2 = comm0("Leftarrow")  #379 (line in Coconut source)
rightarrow2 = comm0("Rightarrow")  #380 (line in Coconut source)
longleftarrow = comm0("longleftarrow")  #381 (line in Coconut source)
longrightarrow = comm0("longrightarrow")  #382 (line in Coconut source)
longleftarrow2 = comm0("Longleftarrow")  #383 (line in Coconut source)
longrightarrow2 = comm0("Longrightarrow")  #384 (line in Coconut source)
longleftrightarrow = comm0("longleftrightarrow")  #385 (line in Coconut source)
longleftrightarrow2 = comm0("Longleftrightarrow")  #386 (line in Coconut source)
nwarrow = comm0("nwarrow")  #387 (line in Coconut source)
nearrow = comm0("nearrow")  #388 (line in Coconut source)
swarrow = comm0("swarrow")  #389 (line in Coconut source)
searrow = comm0("searrow")  #390 (line in Coconut source)
longmapsto = comm0("longmapsto")  #391 (line in Coconut source)
hookleftarrow = comm0("hookleftarrow")  #392 (line in Coconut source)
hookrightarrow = comm0("hookrightarrow")  #393 (line in Coconut source)
leftharpoonup = comm0("leftharpoonup")  #394 (line in Coconut source)
rightharpoonup = comm0("rightharpoonup")  #395 (line in Coconut source)
leftharpoondown = comm0("leftharpoondown")  #396 (line in Coconut source)
rightharpoondown = comm0("rightharpoondown")  #397 (line in Coconut source)


__all__ = [  #400 (line in Coconut source)
    "alpha",  #401 (line in Coconut source)
    "approx",  #402 (line in Coconut source)
    "arccos",  #403 (line in Coconut source)
    "arccot",  #404 (line in Coconut source)
    "arcsin",  #405 (line in Coconut source)
    "arctan",  #406 (line in Coconut source)
    "ast",  #407 (line in Coconut source)
    "atLeast",  #408 (line in Coconut source)
    "atMost",  #409 (line in Coconut source)
    "autoAngleBrackets",  #410 (line in Coconut source)
    "autoBraces",  #411 (line in Coconut source)
    "autoBrackets",  #412 (line in Coconut source)
    "autoParens",  #413 (line in Coconut source)
    "autoSquareBrackets",  #414 (line in Coconut source)
    "bar",  #415 (line in Coconut source)
    "beta",  #416 (line in Coconut source)
    "bigcap",  #417 (line in Coconut source)
    "bigcapFromTo",  #418 (line in Coconut source)
    "bigcup",  #419 (line in Coconut source)
    "bigcupFromTo",  #420 (line in Coconut source)
    "bot",  #421 (line in Coconut source)
    "bullet",  #422 (line in Coconut source)
    "cap",  #423 (line in Coconut source)
    "cdot",  #424 (line in Coconut source)
    "chi",  #425 (line in Coconut source)
    "circ",  #426 (line in Coconut source)
    "cong",  #427 (line in Coconut source)
    "coprod",  #428 (line in Coconut source)
    "coprodFromTo",  #429 (line in Coconut source)
    "cot",  #430 (line in Coconut source)
    "coth",  #431 (line in Coconut source)
    "csc",  #432 (line in Coconut source)
    "cup",  #433 (line in Coconut source)
    "dagger",  #434 (line in Coconut source)
    "dblPipe",  #435 (line in Coconut source)
    "ddagger",  #436 (line in Coconut source)
    "delta",  #437 (line in Coconut source)
    "deltau",  #438 (line in Coconut source)
    "div_",  #439 (line in Coconut source)
    "dot",  #440 (line in Coconut source)
    "downarrow",  #441 (line in Coconut source)
    "downarrow2",  #442 (line in Coconut source)
    "epsilon",  #443 (line in Coconut source)
    "equals",  #444 (line in Coconut source)
    "equation",  #445 (line in Coconut source)
    "equation_",  #446 (line in Coconut source)
    "equiv",  #447 (line in Coconut source)
    "eta",  #448 (line in Coconut source)
    "exists",  #449 (line in Coconut source)
    "forall_",  #450 (line in Coconut source)
    "frac",  #451 (line in Coconut source)
    "gamma",  #452 (line in Coconut source)
    "gammau",  #453 (line in Coconut source)
    "gg",  #454 (line in Coconut source)
    "greaterThan",  #455 (line in Coconut source)
    "hat",  #456 (line in Coconut source)
    "hookleftarrow",  #457 (line in Coconut source)
    "hookrightarrow",  #458 (line in Coconut source)
    "imath",  #459 (line in Coconut source)
    "implies",  #460 (line in Coconut source)
    "in_",  #461 (line in Coconut source)
    "infty",  #462 (line in Coconut source)
    "integral",  #463 (line in Coconut source)
    "integralFromTo",  #464 (line in Coconut source)
    "iota",  #465 (line in Coconut source)
    "jmath",  #466 (line in Coconut source)
    "kappa",  #467 (line in Coconut source)
    "lambda_",  #468 (line in Coconut source)
    "lambdau",  #469 (line in Coconut source)
    "langle",  #470 (line in Coconut source)
    "lceil",  #471 (line in Coconut source)
    "leftarrow",  #472 (line in Coconut source)
    "leftarrow2",  #473 (line in Coconut source)
    "leftharpoondown",  #474 (line in Coconut source)
    "leftharpoonup",  #475 (line in Coconut source)
    "leftrightarrow",  #476 (line in Coconut source)
    "leftrightarrow2",  #477 (line in Coconut source)
    "lessThan",  #478 (line in Coconut source)
    "lfloor",  #479 (line in Coconut source)
    "ll",  #480 (line in Coconut source)
    "ln",  #481 (line in Coconut source)
    "longleftarrow",  #482 (line in Coconut source)
    "longleftarrow2",  #483 (line in Coconut source)
    "longleftrightarrow",  #484 (line in Coconut source)
    "longleftrightarrow2",  #485 (line in Coconut source)
    "longmapsto",  #486 (line in Coconut source)
    "longrightarrow",  #487 (line in Coconut source)
    "longrightarrow2",  #488 (line in Coconut source)
    "mapsto",  #489 (line in Coconut source)
    "math",  #490 (line in Coconut source)
    "mathbf",  #491 (line in Coconut source)
    "mathcal",  #492 (line in Coconut source)
    "mathdefault",  #493 (line in Coconut source)
    "mathDisplay",  #494 (line in Coconut source)
    "mathit",  #495 (line in Coconut source)
    "mathrm",  #496 (line in Coconut source)
    "mathsf",  #497 (line in Coconut source)
    "mathtt",  #498 (line in Coconut source)
    "minusPlus",  #499 (line in Coconut source)
    "mp",  #500 (line in Coconut source)
    "mu",  #501 (line in Coconut source)
    "nearrow",  #502 (line in Coconut source)
    "ni",  #503 (line in Coconut source)
    "nonumber",  #504 (line in Coconut source)
    "notEquals",  #505 (line in Coconut source)
    "notin",  #506 (line in Coconut source)
    "nu",  #507 (line in Coconut source)
    "nwarrow",  #508 (line in Coconut source)
    "odot",  #509 (line in Coconut source)
    "omega",  #510 (line in Coconut source)
    "omegau",  #511 (line in Coconut source)
    "ominus",  #512 (line in Coconut source)
    "operatorname",  #513 (line in Coconut source)
    "oplus",  #514 (line in Coconut source)
    "oslash",  #515 (line in Coconut source)
    "otimes",  #516 (line in Coconut source)
    "overline",  #517 (line in Coconut source)
    "parallel",  #518 (line in Coconut source)
    "partial",  #519 (line in Coconut source)
    "partialOf",  #520 (line in Coconut source)
    "perp",  #521 (line in Coconut source)
    "phi",  #522 (line in Coconut source)
    "phiu",  #523 (line in Coconut source)
    "pi_",  #524 (line in Coconut source)
    "piu",  #525 (line in Coconut source)
    "plusMinus",  #526 (line in Coconut source)
    "pm",  #527 (line in Coconut source)
    "prod",  #528 (line in Coconut source)
    "prodFromTo",  #529 (line in Coconut source)
    "propto",  #530 (line in Coconut source)
    "psi",  #531 (line in Coconut source)
    "psiu",  #532 (line in Coconut source)
    "rangle",  #533 (line in Coconut source)
    "rceil",  #534 (line in Coconut source)
    "rfloor",  #535 (line in Coconut source)
    "rho",  #536 (line in Coconut source)
    "rightarrow",  #537 (line in Coconut source)
    "rightarrow2",  #538 (line in Coconut source)
    "rightharpoondown",  #539 (line in Coconut source)
    "rightharpoonup",  #540 (line in Coconut source)
    "scripts",  #541 (line in Coconut source)
    "searrow",  #542 (line in Coconut source)
    "sec",  #543 (line in Coconut source)
    "setminus",  #544 (line in Coconut source)
    "sigma",  #545 (line in Coconut source)
    "sigmau",  #546 (line in Coconut source)
    "sim",  #547 (line in Coconut source)
    "simeq",  #548 (line in Coconut source)
    "star",  #549 (line in Coconut source)
    "subscript",  #550 (line in Coconut source)
    "subset",  #551 (line in Coconut source)
    "subseteq",  #552 (line in Coconut source)
    "sumFromTo",  #553 (line in Coconut source)
    "superscript",  #554 (line in Coconut source)
    "supset",  #555 (line in Coconut source)
    "supseteq",  #556 (line in Coconut source)
    "swarrow",  #557 (line in Coconut source)
    "tau",  #558 (line in Coconut source)
    "tcos",  #559 (line in Coconut source)
    "tcosh",  #560 (line in Coconut source)
    "texp",  #561 (line in Coconut source)
    "theta",  #562 (line in Coconut source)
    "thetau",  #563 (line in Coconut source)
    "tilde",  #564 (line in Coconut source)
    "times",  #565 (line in Coconut source)
    "tlog",  #566 (line in Coconut source)
    "to",  #567 (line in Coconut source)
    "totald",  #568 (line in Coconut source)
    "totaldOf",  #569 (line in Coconut source)
    "tsin",  #570 (line in Coconut source)
    "tsinh",  #571 (line in Coconut source)
    "tsqrt",  #572 (line in Coconut source)
    "tsum",  #573 (line in Coconut source)
    "ttan",  #574 (line in Coconut source)
    "ttanh",  #575 (line in Coconut source)
    "uparrow",  #576 (line in Coconut source)
    "uparrow2",  #577 (line in Coconut source)
    "updownarrow",  #578 (line in Coconut source)
    "updownarrow2",  #579 (line in Coconut source)
    "uplus",  #580 (line in Coconut source)
    "upsilon",  #581 (line in Coconut source)
    "upsilonu",  #582 (line in Coconut source)
    "varepsilon",  #583 (line in Coconut source)
    "varphi",  #584 (line in Coconut source)
    "varpi",  #585 (line in Coconut source)
    "varrho",  #586 (line in Coconut source)
    "varsigma",  #587 (line in Coconut source)
    "vartheta",  #588 (line in Coconut source)
    "vec",  #589 (line in Coconut source)
    "vee",  #590 (line in Coconut source)
    "wedge",  #591 (line in Coconut source)
    "widehat",  #592 (line in Coconut source)
    "widetilde",  #593 (line in Coconut source)
    "xi",  #594 (line in Coconut source)
    "xiu",  #595 (line in Coconut source)
    "zeta"]  #596 (line in Coconut source)
