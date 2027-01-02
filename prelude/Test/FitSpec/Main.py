#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf26a1b3d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/FitSpec/Main.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.FitSpec.Main: programs that report on properties, as their command line says.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import Unit  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import Flag  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagArg  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagNone  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagReq  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import Mode  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import mode  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import processArgs  #9 (line in Coconut source)
from prelude.System.IO import IO  #18 (line in Coconut source)
from prelude.Test.FitSpec.Engine import Properties  #19 (line in Coconut source)
import prelude.Test.FitSpec.Report as _Report  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.FitSpec.Report")  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Test.FitSpec.Report import *  # NOQA (re-exported)  #21 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def _number(names: _coconut.typing.Sequence[str], field: str, more: str) -> Flag[Args]:  #24 (line in Coconut source)
    return _coconut_tail_call_of(flagReq)(names, lambda s, a: _with_number(field, s, a), "NUM", more)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #24 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def _with_number(field: str, s: str, a: Args) -> Either[str, Args]:  #28 (line in Coconut source)
    _coconut_where_n_0 = safe_call(int, s)  #32 (line in Coconut source)


    if _coconut_where_n_0.error is None:  #29 (line in Coconut source)
        return _coconut_tail_call_of(Right)(a._replace(**{field: _coconut_where_n_0.result}))  #29 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected a number, not {s}")  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_number)  #28 (line in Coconut source)


_WAYS: T.Mapping[str, ShowMutantAs] = {  #35 (line in Coconut source)
    "tuple": Tuple(),  #36 (line in Coconut source)
    "nestedtuple": NestedTuple(),  #37 (line in Coconut source)
    "definition": Definition(),  #38 (line in Coconut source)
    "bindings": Bindings()}  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _options(args: Args) -> Mode[Args]:  #43 (line in Coconut source)
    return _coconut_tail_call_of(mode)(  #43 (line in Coconut source)
        "fitspec",  #44 (line in Coconut source)
        args,  #45 (line in Coconut source)
        "Refine property-sets for functional testing",  #46 (line in Coconut source)
        flagArg(lambda s, a: Right(a._replace(extra=[*a.extra, s])), "extra arguments"), [  #47 (line in Coconut source)
            _number(  #49 (line in Coconut source)
                ["m", "nmutants"], "nMutants", "(starting) number of function mutations"),  #50 (line in Coconut source)
            _number(  #52 (line in Coconut source)
                ["n", "ntests"], "nTests", "(starting) number of test values (each prop.)"),  #53 (line in Coconut source)
            _number(["t", "s", "timeout"], "timeout", "timeout in seconds, 0 for just T*M"),  #55 (line in Coconut source)
            _number(["r", "rows"], "rows", "how many rows of results to show"),  #56 (line in Coconut source)
            flagNone(["v", "verbose"], ((lambda _coconut_obj: _coconut_obj._replace(verbose=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=True)), "activate verbose output"),  #57 (line in Coconut source)
            flagReq(  #58 (line in Coconut source)
                ["a", "showmutantas"],  #59 (line in Coconut source)
                lambda s, a: Right(a._replace(showMutantAs=_WAYS[s.lower()])) if s.lower() in _WAYS  #60 (line in Coconut source)
                else Left(f"expected one of {', '.join(_WAYS)}, not {s}"),  #61 (line in Coconut source)
                "type",  #62 (line in Coconut source)
                "how to show mutants (tuple / nestedtuple / definition / bindings)")])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #43 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def getArgsWith(args: Args) -> IO[Args]:  #69 (line in Coconut source)
    """
    getArgsWith :: Args -> IO Args
    -- with the changes that the command line makes
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(processArgs)(_options(args))  #74 (line in Coconut source)


#: getArgs :: IO Args
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getArgsWith)  #69 (line in Coconut source)


getArgs: IO[Args] = getArgsWith(args)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def mainWith(  #82 (line in Coconut source)
    args: Args,  #83 (line in Coconut source)
    f: T.Any,  #84 (line in Coconut source)
    properties: Properties,  #85 (line in Coconut source)
    tp: T.Any=None  #86 (line in Coconut source)
    ) -> IO[Unit]:  #87 (line in Coconut source)
    """
    mainWith :: (Mutable a, ShowMutable a) => Args -> a -> (a -> [Property]) -> IO ()
    """  #90 (line in Coconut source)
    return reportWith(await getArgsWith(args), f, properties, tp)  #91 (line in Coconut source)



@_coconut_tco  #94 (line in Coconut source)
def defaultMain(f: T.Any, properties: Properties, tp: T.Any=None) -> IO[Unit]:  #94 (line in Coconut source)
    """
    defaultMain :: (Mutable a, ShowMutable a) => a -> (a -> [Property]) -> IO ()
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(mainWith)(args, f, properties, tp)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMain)  #94 (line in Coconut source)


__all__ = [  #101 (line in Coconut source)
    "defaultMain",  #102 (line in Coconut source)
    "getArgs",  #103 (line in Coconut source)
    "getArgsWith",  #104 (line in Coconut source)
    "mainWith"]  #105 (line in Coconut source)
__all__.extend(_Report.__all__)  # NOQA (re-exported; pyright reads this form)  #107 (line in Coconut source)
