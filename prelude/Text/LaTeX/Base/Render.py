#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffdddbf4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Render (the HaTeX package): LaTeX, and what goes in it, as
text. Your own types can be rendered if they have a __render__() method.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.Data.ByteString import readFile  #12 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #12 (line in Coconut source)
from prelude.Numeric import showFFloat  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import protectString  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import render_number  #15 (line in Coconut source)


class Render(T.Protocol):  #23 (line in Coconut source)
    """
    class Show a => Render a where
        render :: a -> Text
    -- implemented by the __render__() method
    """  #28 (line in Coconut source)
    def __render__(self) -> str:  #29 (line in Coconut source)
        ...  #29 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #29 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def render(x: T.Any) -> str:  #32 (line in Coconut source)
        """
    render :: Render a => a -> Text
    -- a str is escaped, and what's in a list is between square brackets
    """  #32 (line in Coconut source)

        _coconut_case_x_0 = x  #38 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__render__"):  #38 (line in Coconut source)
            return method(_coconut_case_x_0, "__render__")()  #38 (line in Coconut source)
        if _coconut.isinstance(x, str):  #39 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #39 (line in Coconut source)
            return protectString(_coconut_case_x_1)  #39 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #40 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #40 (line in Coconut source)
            return "true" if _coconut_case_x_2 else "false"  #40 (line in Coconut source)
        _coconut_case_item_0 = x  #41 (line in Coconut source)
        if _coconut.bool():  #41 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #41 (line in Coconut source)
            return render_number(_coconut_case_x_3)  #41 (line in Coconut source)
        _coconut_case_item_1 = x  #42 (line in Coconut source)
        if _coconut.bool():  #42 (line in Coconut source)
            xs = _coconut_sentinel  #42 (line in Coconut source)
            return f"[{renderCommas(xs)}]"  #42 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #43 (line in Coconut source)
        return noInstance("Render", _coconut_case_x_4)  #43 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #32 (line in Coconut source)
    def render(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    render :: Render a => a -> Text
    -- a str is escaped, and what's in a list is between square brackets
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)
                if (defines)(x, "__render__"):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__render__"))()  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #39 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #39 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)

                return _coconut_tail_call_of(protectString)(x)  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, bool):  #40 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                x = _coconut_match_set_name_x  #40 (line in Coconut source)

                return "true" if x else "false"  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, float, _Fraction)):  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)

                return _coconut_tail_call_of(render_number)(x)  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #42 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, (list, tuple)):  #42 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #42 (line in Coconut source)

                return f"[{renderCommas(xs)}]"  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                x = _coconut_match_set_name_x  #43 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Render", x)  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def render', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




def renderAppend(xs: _coconut.typing.Iterable[T.Any]) -> str:  #46 (line in Coconut source)
    """
    renderAppend :: Render a => [a] -> Text
    """  #49 (line in Coconut source)
    return "".join(map(render, xs))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAppend)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def renderChars(c: str, xs: _coconut.typing.Iterable[T.Any]) -> str:  #53 (line in Coconut source)
    """
    renderChars :: Render a => Char -> [a] -> Text
    -- with c between them
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(c.join)(map(render, xs))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChars)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def renderCommas(xs: _coconut.typing.Iterable[T.Any]) -> str:  #61 (line in Coconut source)
    """
    renderCommas :: Render a => [a] -> Text
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(renderChars)(",", xs)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCommas)  #61 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def renderFile(path: str, x: T.Any) -> IO[Unit]:  #68 (line in Coconut source)
    """
    renderFile :: Render a => FilePath -> a -> IO ()
    -- (in UTF-8)
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: render(x).encode("utf-8")).__bind__)(_coconut_partial(writeFile, path))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFile)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def readFileTex(path: str) -> IO[str]:  #76 (line in Coconut source)
    """
    readFileTex :: FilePath -> IO Text
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")), readFile(path))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFileTex)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def rendertex(x: T.Any) -> LaTeX:  #83 (line in Coconut source)
    """
    rendertex :: (Render a, LaTeXC l) => a -> l
    -- something rendered, as LaTeX
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(TeXRaw)(render(x))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendertex)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def showFloat(x: float) -> str:  #91 (line in Coconut source)
    """
    showFloat :: RealFloat a => a -> String
    -- with five digits after the point
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(showFFloat(Just(5), x))("")  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFloat)  #91 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "readFileTex",  #100 (line in Coconut source)
    "Render",  #101 (line in Coconut source)
    "render",  #102 (line in Coconut source)
    "renderAppend",  #103 (line in Coconut source)
    "renderChars",  #104 (line in Coconut source)
    "renderCommas",  #105 (line in Coconut source)
    "renderFile",  #106 (line in Coconut source)
    "rendertex",  #107 (line in Coconut source)
    "showFloat"]  #108 (line in Coconut source)
