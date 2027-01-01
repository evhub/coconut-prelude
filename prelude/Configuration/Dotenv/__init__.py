#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28b121ef

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Configuration/Dotenv/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Configuration.Dotenv: environment variables from .env files (the dotenv package).

    unIO(loadFile(defaultConfig))  # from .env, except for variables that are set already
    unIO(onMissingFile(loadFile(defaultConfig), load(False, [("PORT", "80")])))

A line of a file is NAME=value. In a value, unless it's in single quotes, $NAME and ${NAME}
are other variables, and $(command) is what a program writes when it's run:

    # where things are
    ROOT="$HOME/project"
    LOGS=${ROOT}/logs
    USER=$(whoami)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.foldable import mapM_  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import ioError  #21 (line in Coconut source)
from prelude.base.io import putStrLn  #21 (line in Coconut source)
from prelude.base.io import userError  #21 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Configuration.Dotenv.Environment import getEnvironment  #23 (line in Coconut source)
from prelude.Configuration.Dotenv.Environment import lookupEnv  #23 (line in Coconut source)
from prelude.Configuration.Dotenv.Environment import setEnv  #23 (line in Coconut source)
from prelude.Configuration.Dotenv.Parse import configParser  #24 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import interpolateParsedVariables  #25 (line in Coconut source)
from prelude.Configuration.Dotenv.Types import Config  #26 (line in Coconut source)
from prelude.Configuration.Dotenv.Types import defaultConfig  #26 (line in Coconut source)
from prelude.Control.Monad import mapM  #27 (line in Coconut source)
from prelude.Control.Monad import when  #27 (line in Coconut source)
from prelude.Control.Monad.Catch import catchIf  #28 (line in Coconut source)
from prelude.Data.Text.IO.Utf8 import readFile  #29 (line in Coconut source)
from prelude.System.IO.Error import isDoesNotExistError  #30 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #31 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #31 (line in Coconut source)


@do  #34 (line in Coconut source)
@_coconut_lazy_annotated  #35 (line in Coconut source)
async def _set(config: Config, name: str, value: str) -> IO[Unit]:  #35 (line in Coconut source)
    current = await lookupEnv(name)  #36 (line in Coconut source)
    if (isinstance)(current, Just) and not config.configOverride:  #37 (line in Coconut source)
        return pure(())  #38 (line in Coconut source)
    await when(  #39 (line in Coconut source)
        config.configVerbose or config.configDryRun,  #40 (line in Coconut source)
        putStrLn(f"[INFO]: Load env '{name}' with value '{value}'"))  #41 (line in Coconut source)
    return setEnv(name, value)  #43 (line in Coconut source)


# (dict keeps the last value of each)

@_coconut_tco  #47 (line in Coconut source)
def _set_all(config: Config, variables: T.List[(_coconut.typing.Tuple[str, str])]) -> IO[Unit]:  #47 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_set(config, name, value)) for [name, value] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #49 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_tco  #48 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #48 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #48 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #48 (line in Coconut source)
                name = _coconut.unmatched  #49 (line in Coconut source)
                value = _coconut.unmatched  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #48 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[1]  #48 (line in Coconut source)
            if _coconut_match_kwargs:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            name = _coconut_match_set_name_name  #48 (line in Coconut source)
            value = _coconut_match_set_name_value  #48 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #48 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)
            return _coconut_tail_call_of(_set)(config, name, value)  #49 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)(  #48 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_set(config, name, value)) for [name, value] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #49 (line in Coconut source)
        sorted(dict(variables).items()))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def load(override: bool, variables: T.List[(_coconut.typing.Tuple[str, str])]) -> IO[Unit]:  #54 (line in Coconut source)
    """
    load :: MonadIO m => Bool -> [(String, String)] -> m ()
    -- sets variables, and with True, also those that are set already
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(_set_all)(defaultConfig._replace(configOverride=override), variables)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(load)  #54 (line in Coconut source)


@do  #62 (line in Coconut source)
@_coconut_lazy_annotated  #63 (line in Coconut source)
async def _parse_all(paths: T.List[str]) -> IO[T.List[(_coconut.typing.Tuple[str, str])]]:  #63 (line in Coconut source)
    files = await mapM(parseFile, paths) if paths else []  #64 (line in Coconut source)
    return pure([variable for file in files for variable in file])  #65 (line in Coconut source)



@do  #68 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
async def loadFile(config: Config) -> IO[Unit]:  #69 (line in Coconut source)
    """
    loadFile :: MonadIO m => Config -> m ()
    -- sets the variables in the files. It's an ErrorCall if one of the example files' isn't
    -- set by then, and an IOError if one is there twice when that isn't allowed
    """  #74 (line in Coconut source)
    environment = await getEnvironment  #75 (line in Coconut source)
    variables = await _parse_all(config.configPath)  #76 (line in Coconut source)
    needed = await _parse_all(config.configExamplePath if config.configPath else [])  #77 (line in Coconut source)
    present = {name for name, _ in [*environment, *variables]}  #78 (line in Coconut source)
    missing = [name for name, _ in needed if name not in present]  #79 (line in Coconut source)
    if missing:  #80 (line in Coconut source)
        return error(  #81 (line in Coconut source)
            "The following variables are present in "  #82 (line in Coconut source)
            + _paths("one of ", config.configExamplePath)  #83 (line in Coconut source)
            + ", but not set in the current environment, or "  #84 (line in Coconut source)
            + f"{_paths('any of ', config.configPath)}: {', '.join(missing)}")  #85 (line in Coconut source)
    names = [name for name, _ in variables]  #87 (line in Coconut source)
    repeated = [name for i, name in enumerate(names) if name in names[i + 1:]]  #88 (line in Coconut source)
    if repeated and not config.allowDuplicates:  #89 (line in Coconut source)
        return ioError(  #90 (line in Coconut source)
            userError(  #91 (line in Coconut source)
                f"[ERROR]: Env '{repeated[0]}' is duplicated in a dotenv file. "  #92 (line in Coconut source)
                + "Please, fix that (or remove --no-dups)."))  #93 (line in Coconut source)
    return _set_all(config, variables)  #96 (line in Coconut source)



def _paths(prefix: str, paths: T.List[str]) -> str:  #99 (line in Coconut source)
    return (prefix if len(paths) > 1 else "") + ", ".join(paths)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths)  #99 (line in Coconut source)


@do  #103 (line in Coconut source)
@_coconut_lazy_annotated  #104 (line in Coconut source)
async def parseFile(path: str) -> IO[T.List[(_coconut.typing.Tuple[str, str])]]:  #104 (line in Coconut source)
    """
    parseFile :: MonadIO m => FilePath -> m [(String, String)]
    -- a file's variables, without setting them. A file that can't be parsed is an ErrorCall
    """  #108 (line in Coconut source)
    contents = await readFile(path)  #109 (line in Coconut source)
    _coconut_case_match_to_0 = parse(configParser, path, contents)  #110 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #111 (line in Coconut source)
        _coconut_match_set_name_e = _coconut.unmatched  #111 (line in Coconut source)
        e = _coconut.unmatched  #111 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #111 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #111 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_1[0]  #111 (line in Coconut source)
            _coconut_case_match_check_0 = True  #111 (line in Coconut source)
    if _coconut_case_match_check_0:  #111 (line in Coconut source)
        e = _coconut_match_set_name_e  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
        return error(errorBundlePretty(e))  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
            _coconut_match_set_name_variables = _coconut.unmatched  #113 (line in Coconut source)
            variables = _coconut.unmatched  #113 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #113 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #113 (line in Coconut source)
                _coconut_match_set_name_variables = _coconut_match_temp_2[0]  #113 (line in Coconut source)
                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
        if _coconut_case_match_check_0:  #113 (line in Coconut source)
            variables = _coconut_match_set_name_variables  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
            return interpolateParsedVariables(variables)  #114 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #110 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #110 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def onMissingFile(action: IO[_coconut_typevar_A_0], handler: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #117 (line in Coconut source)
    """
    onMissingFile :: MonadCatch m => m a -> m a -> m a
    -- does something else if a file isn't there
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(catchIf)(isDoesNotExistError, action, const(handler))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onMissingFile)  #117 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "load",  #126 (line in Coconut source)
    "loadFile",  #127 (line in Coconut source)
    "parseFile",  #128 (line in Coconut source)
    "onMissingFile",  #129 (line in Coconut source)
    "configParser",  #130 (line in Coconut source)
    "Config",  #131 (line in Coconut source)
    "defaultConfig"]  #132 (line in Coconut source)
