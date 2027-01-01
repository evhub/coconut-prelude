#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18e49ad9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Provider/Metadata.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Provider.Metadata (the hakyll package): files that start with YAML,
between lines of ---.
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



import re as _re  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Data.Aeson import Null  #13 (line in Coconut source)
from prelude.Data.Aeson import Object  #13 (line in Coconut source)
from prelude.Data.Aeson import Value  #13 (line in Coconut source)
from prelude.Data.Yaml import decodeEither_  #14 (line in Coconut source)
from prelude.Data.Yaml.Internal import AesonException  #15 (line in Coconut source)
from prelude.Data.Yaml.Internal import ParseException  #15 (line in Coconut source)
from prelude.Hakyll.Core.Util.File import readText  #16 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #17 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import Metadata  #18 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Internal import _lookup  #19 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Internal import Provider  #19 (line in Coconut source)
from prelude.Hakyll.Core.Provider.Internal import resourceFilePath  #19 (line in Coconut source)


class MetadataException(Exception):  #22 (line in Coconut source)
    """
    data MetadataException = MetadataException FilePath ParseException
    """  #25 (line in Coconut source)

    def __init__(self, path: str, err: ParseException) -> None:  #27 (line in Coconut source)
        super().__init__(path, err)  #28 (line in Coconut source)


    def __str__(self) -> str:  #30 (line in Coconut source)
        _coconut_where_path_0, _coconut_where_err_0 = self.args  #31 (line in Coconut source)


        return f"{_coconut_where_path_0}: {_coconut_where_err_0}{_hint(str(_coconut_where_err_0))}"  #30 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #31 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)

def _hint(problem: str) -> str:  #34 (line in Coconut source)
    if "mapping values are not allowed in this context" in problem:  #35 (line in Coconut source)
        return (  #36 (line in Coconut source)
            "\nHint: if the metadata value contains characters such\n"  #37 (line in Coconut source)
            + "as ':' or '-', try enclosing it in quotes.")  #38 (line in Coconut source)
    if "expected an object" in problem.lower():  #40 (line in Coconut source)
        return "\nHint: in metadata, keys and values are separated by a colon *and* a space."  #41 (line in Coconut source)
    return ""  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hint)  #34 (line in Coconut source)


@do  #45 (line in Coconut source)
@_coconut_lazy_annotated  #46 (line in Coconut source)
async def loadMetadata(  #46 (line in Coconut source)
    provider: Provider,  #47 (line in Coconut source)
    name: Identifier  #48 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Metadata, Maybe[str]])]:  #49 (line in Coconut source)
    """
    loadMetadata :: Provider -> Identifier -> IO (Metadata, Maybe String)
    -- from a file and the .metadata file beside it, and what's in the file
    --  after its own, if it has any
    """  #54 (line in Coconut source)
    path = resourceFilePath(provider, name)  #55 (line in Coconut source)
    has_header = await probablyHasMetadataHeader(path)  #56 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((metadata, Just(body))) for [metadata, body] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
    else:  #57 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_match_set_name_metadata = _coconut.unmatched  #57 (line in Coconut source)
                _coconut_match_set_name_body = _coconut.unmatched  #57 (line in Coconut source)
                metadata = _coconut.unmatched  #57 (line in Coconut source)
                body = _coconut.unmatched  #57 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((metadata, body))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((metadata, body))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
            _coconut_match_set_name_metadata = _coconut_match_temp_0[0]  #57 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_match_temp_0[1]  #57 (line in Coconut source)
            if _coconut_match_kwargs:  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((metadata, body))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
            metadata = _coconut_match_set_name_metadata  #57 (line in Coconut source)
            body = _coconut_match_set_name_body  #57 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #57 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((metadata, body))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
            return (metadata, Just(body))  #59 (line in Coconut source)

    metadata, body = await (  #57 (line in Coconut source)
        loadMetadataHeader(path).__fmap__(  #58 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((metadata, Just(body))) for [metadata, body] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #59 (line in Coconut source)
        if has_header else pure((frozendict(), Nothing())))  #61 (line in Coconut source)
    info = _lookup(provider.providerFiles, name)  #63 (line in Coconut source)
    beside = await (  #64 (line in Coconut source)
        loadMetadataFile(resourceFilePath(provider, info.resourceInfoMetadata.x))  #65 (line in Coconut source)
        if info is not None and (isinstance)(info.resourceInfoMetadata, Just)  #66 (line in Coconut source)
        else pure(frozendict()))  #67 (line in Coconut source)
    return pure((frozendict({**beside, **metadata}), body))  #69 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _checked(path: str, result: Either[ParseException, _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #72 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #72 (line in Coconut source)
        lambda err: throwIO(MetadataException(path, err)), pure, result)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def loadMetadataHeader(path: str) -> IO[(_coconut.typing.Tuple[Metadata, str])]:  #77 (line in Coconut source)
    """
    loadMetadataHeader :: FilePath -> IO (Metadata, String)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(readText(path).__bind__)(lambda text: _checked(path, parsePage(text)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadMetadataHeader)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def loadMetadataFile(path: str) -> IO[Metadata]:  #84 (line in Coconut source)
    """
    loadMetadataFile :: FilePath -> IO Metadata
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(readText(path).__bind__)(lambda text: _checked(path, parseMetadata(text)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadMetadataFile)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def probablyHasMetadataHeader(path: str) -> IO[bool]:  #91 (line in Coconut source)
    """
    probablyHasMetadataHeader :: FilePath -> IO Bool
    -- whether its first line is ---, without reading the rest of it
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _starts_with_dashes(path))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(probablyHasMetadataHeader)  #91 (line in Coconut source)


def _starts_with_dashes(path: str) -> bool:  #99 (line in Coconut source)
    with open(path, "rb") as file:  #100 (line in Coconut source)
        return _re.match(br"-{3,}(?=[\r\n]|\Z)", file.read(1024)) is not None  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starts_with_dashes)  #99 (line in Coconut source)


def splitMetadata(text: str) -> (_coconut.typing.Tuple[Maybe[str], str]):  #104 (line in Coconut source)
    """
    splitMetadata :: String -> (Maybe String, String)
    """  #107 (line in Coconut source)
    dashes = _re.match(r"(-{3,})(?=[\r\n]|\Z)", text)  #108 (line in Coconut source)
    if not dashes:  #109 (line in Coconut source)
        return Nothing(), text  #110 (line in Coconut source)
    size = dashes.end()  #111 (line in Coconut source)
    # (it ends at a line that starts with as many -s or .s)
    end = _re.compile(fr"[\r\n][-.]{{{size}}}(?![-.])").search(text, size)  #113 (line in Coconut source)
    if not end:  #114 (line in Coconut source)
        return Nothing(), text  #115 (line in Coconut source)
    return (  #116 (line in Coconut source)
        Just("\n" + text[size:end.start()]),  #117 (line in Coconut source)
        text[end.end():].lstrip("\t ").lstrip("\r\n"))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMetadata)  #104 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def parseMetadata(text: str) -> Either[ParseException, Metadata]:  #122 (line in Coconut source)
    """
    parseMetadata :: String -> Either ParseException Metadata
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(decodeEither_(Value, text).__bind__)(_as_metadata)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMetadata)  #122 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _as_metadata(value: Value) -> Either[ParseException, Metadata]:  #129 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        if _coconut.isinstance(value, Object):  #131 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(Object)(value))[0]  #131 (line in Coconut source)
            return Right(frozendict(fields))  #131 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #132 (line in Coconut source)
            return Right(frozendict())  #132 (line in Coconut source)
        return Left(AesonException(  #133 (line in Coconut source)
            f"Error in $: expected an object, but encountered {type(value).__name__}"))  #134 (line in Coconut source)


else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'Value', "return": 'Either[ParseException, Metadata]'})  #129 (line in Coconut source)
    def _as_metadata(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #131 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Object, 'Object', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_2[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #131 (line in Coconut source)
                        _coconut_match_check_0 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Object, 'Object', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #131 (line in Coconut source)

                return _coconut_tail_call_of(Right)(frozendict(fields))  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #132 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Null, 'Null', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #132 (line in Coconut source)
                        _coconut_match_check_0 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Null, 'Null', 0, ())  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)

                return _coconut_tail_call_of(Right)(frozendict())  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #133 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_5  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                value = _coconut_match_set_name_value  #133 (line in Coconut source)

                return _coconut_tail_call_of(Left)(AesonException(  #133 (line in Coconut source)
                    f"Error in $: expected an object, but encountered {type(value).__name__}"))  #134 (line in Coconut source)



        if not _coconut_match_check_0:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_metadata', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #129 (line in Coconut source)




@_coconut_tco  #138 (line in Coconut source)
def parsePage(text: str) -> Either[ParseException, (_coconut.typing.Tuple[Metadata, str])]:  #138 (line in Coconut source)
    """
    parsePage :: String -> Either ParseException (Metadata, String)
    """  #141 (line in Coconut source)
    metadata, body = splitMetadata(text)  #142 (line in Coconut source)
    if not ((isinstance)(metadata, Just)):  #143 (line in Coconut source)
        return _coconut_tail_call_of(Right)((frozendict(), body))  #144 (line in Coconut source)
    return _coconut_tail_call_of(parseMetadata(metadata.x).__fmap__)(lambda fields: (fields, body))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePage)  #138 (line in Coconut source)


__all__ = [  #148 (line in Coconut source)
    "MetadataException",  #149 (line in Coconut source)
    "loadMetadata",  #150 (line in Coconut source)
    "loadMetadataHeader",  #151 (line in Coconut source)
    "loadMetadataFile",  #152 (line in Coconut source)
    "probablyHasMetadataHeader",  #153 (line in Coconut source)
    "splitMetadata",  #154 (line in Coconut source)
    "parseMetadata",  #155 (line in Coconut source)
    "parsePage"]  #156 (line in Coconut source)
